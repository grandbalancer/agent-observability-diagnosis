"""Загрузка обезличенных разборов и запусков агента в два проекта Langfuse."""
import argparse
from datetime import datetime, timedelta
from pathlib import Path
from time import sleep

import httpx
from dotenv import dotenv_values

from benchmarks.harness.common import ROOT, sha256

from .prompts import sync
from .restore_path import records


def uid(*parts):
    return sha256("/".join(map(str, parts)).encode())[:32]


def iso(start, ms=0):
    return (start + timedelta(milliseconds=ms or 0)).isoformat().replace("+00:00", "Z")


def event(kind, body, timestamp):
    return {"id": uid(kind, body["id"]), "type": kind, "timestamp": timestamp, "body": body}


def events(row, trace_id, name, session, versions, *, agent=False, links=None):
    start = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
    meta = row["metadata"]
    duration = (row.get("duration_ms") if agent else meta.get("duration_ms")) or 0
    # JunkieRef ставит started_at в конце run. Для архивных трейсов известно только время импорта.
    if agent and duration:
        start -= timedelta(milliseconds=duration)
    time = iso(start)
    root = {"id": trace_id, "sessionId": session, "timestamp": time, "name": name,
            "input": row["input"], "output": row["output"], "metadata": meta}
    yield event("trace-create", root, time)
    parent = uid(trace_id, "root")
    yield event("span-create", {"id": parent, "traceId": trace_id, "name": "agent" if agent else "analysis",
                               "startTime": time, "endTime": iso(start, duration),
                               "input": row["input"], "output": row["output"]}, time)
    for index, span in enumerate(row["spans"]):
        details = {k: v for k, v in span.items() if k not in ("input", "output", "name")}
        if links and span["output"].get("trace_id") in links:
            details["agent_url"] = links[span["output"]["trace_id"]]
        offset = span.get("start_ms") or 0
        if agent and "start_ms" not in span:
            details["timing"] = "duration_only" if span.get("duration_ms") is not None else "unknown"
        body = {"id": uid(trace_id, index), "traceId": trace_id, "parentObservationId": parent,
                "name": span["name"], "input": span["input"], "output": span["output"],
                "startTime": iso(start, offset), "endTime": iso(start, offset + (span.get("duration_ms") or 0)),
                "metadata": details}
        if span.get("error"):
            body.update(level="ERROR", statusMessage=span["error"])
        kind = "span-create"
        if span.get("model"):
            kind = "generation-create"
            n_in, n_out = span["input_tokens"], span["output_tokens"]
            usage = {"input": n_in, "output": n_out, "total": n_in + n_out, "unit": "TOKENS"}
            if span.get("cost_kind") != "reserved_upper_bound":
                usage["totalCost"] = span["cost_usd"]
            body.update(model=span["model"], usage=usage)
            for prompt, version in versions.items():
                if version["sha256"] == span.get("prompt_sha256"):
                    body.update(promptName=prompt, promptVersion=version["version"])
                    break
        yield event(kind, body, time)


def batches(rows, env, versions):
    host = env["LANGFUSE_HOST"]
    diagnosis = f"{host}/project/{env['LANGFUSE_PROJECT_ID']}/traces/"
    agents = f"{host}/project/{env['LANGFUSE_AGENT_PROJECT_ID']}/traces/"
    for row in rows:
        session = row["analysis_id"]
        links = {}
        for agent in row["agents"]:
            source = agent["trace_id"]
            # Один исходный трейс может участвовать в разных разборах.
            key = uid(session, source)
            links[source] = agents + key
            agent["metadata"].update(trace_id=source, analysis_id=session, analysis_url=diagnosis + session)
            yield "LANGFUSE_AGENT_", events(agent, key, row["name"] + "-agent", session, versions, agent=True)
        row["metadata"]["agent_url"] = links.get(row["trace_id"])
        yield "LANGFUSE_", events(row, session, row["name"], session, versions, links=links)


def send(client, batch):
    for attempt in range(3):
        try:
            result = client.post("ingestion", json={"batch": batch}).raise_for_status().json()
        except (httpx.TimeoutException, httpx.NetworkError):
            if attempt == 2:
                raise
            sleep(2 ** attempt)
            continue
        if result["errors"] or len(result["successes"]) != len(batch):
            raise RuntimeError(f"Ошибка загрузки. Первые записи {result['errors'][:2]}")
        return len(batch)


def upload(path):
    versions = sync()
    env = dotenv_values(ROOT / ".env")
    for prefix in ("LANGFUSE_AGENT_", "LANGFUSE_"):
        auth = (env[prefix + "PUBLIC_KEY"], env[prefix + "SECRET_KEY"])
        count = 0
        batch = []
        with httpx.Client(base_url=env["LANGFUSE_HOST"] + "/api/public/", auth=auth,
                          timeout=90, trust_env=False) as client:
            for target, group in batches(records(path), env, versions):
                if target != prefix:
                    continue
                batch.extend(group)
                if len(batch) >= 100:
                    count += send(client, batch)
                    batch.clear()
            if batch:
                count += send(client, batch)
        print(env[prefix + "PROJECT_ID"], count, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("journal", type=Path)
    upload(parser.parse_args().journal)
