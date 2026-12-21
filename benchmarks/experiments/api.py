"""Локальный замер от отправки запроса до ID и до получения готового отчёта."""

import json
from concurrent.futures import ThreadPoolExecutor
from math import ceil
from pathlib import Path
from socket import socket
from tempfile import TemporaryDirectory
from threading import Thread
from time import perf_counter, sleep

import httpx
import uvicorn

from diagnose.api import create_app
from diagnose.common import json_bytes
from diagnose.service import Project

EXAMPLES = Path(__file__).resolve().parents[2] / "examples"


def measure(client, body, expected):
    start = perf_counter()
    response = client.post("/analyses", content=body)
    if response.status_code == 429:
        return None
    key = response.raise_for_status().json()["analysis_id"]
    received = perf_counter()
    while perf_counter() - start < 60:
        data = client.get(f"/analyses/{key}").raise_for_status().json()
        if data["status"] == "completed":
            elapsed = (perf_counter() - start) * 1000
            if data["report"]["status"] != expected:
                raise ValueError("Изменился результат проверки примера")
            return (received - start) * 1000, data["timing_ms"]["queue"], data["timing_ms"]["total"], elapsed
        if data["status"] == "failed":
            raise RuntimeError(data["error_code"])
        sleep(0.025)
    raise TimeoutError("За минуту не получили отчёт")


def series(client, body, count, parallel, expected):
    with ThreadPoolExecutor(parallel) as pool:
        rows = [r for r in pool.map(lambda _: measure(client, body, expected), range(count)) if r]
    print(f"{len(body)} байт, клиентов {parallel}, готово {len(rows)}/{count}, HTTP 429 у {count - len(rows)}")
    for name, values in zip(("ID", "Очередь", "Сервер", "Клиент"), zip(*rows)):
        ordered = sorted(values)
        p50, p95 = (ordered[ceil(p * len(rows)) - 1] for p in (.5, .95))
        print(f"  {name}, P50 и P95 в мс {p50:.1f} и {p95:.1f}")


def run(client):
    body = json_bytes({"project": "dispatch", "trace_id": "dispatch-01"})
    series(client, body, 100, 4, "confirmed")
    series(client, body, 12, 12, "confirmed")
    trace = json.loads((EXAMPLES / "booking/trace.json").read_bytes())
    for size in (23.4, 53.4):
        trace["observations"][1]["input"]["flight"] = "X" * round(size * 1024**2)
        series(client, json_bytes({"project": "booking", "trace": trace}), 3, 1, "probable")


if __name__ == "__main__":
    projects = {name: Project.load(EXAMPLES / name / "project.json") for name in ("dispatch", "booking")}
    with TemporaryDirectory() as tmp, socket() as listener:
        listener.bind(("127.0.0.1", 0))
        app = create_app(projects, Path(tmp))
        server = uvicorn.Server(uvicorn.Config(app, log_level="warning", access_log=False))
        thread = Thread(target=server.run, args=([listener],))
        thread.start()
        try:
            while not server.started and thread.is_alive():
                sleep(0.01)
            url = f"http://127.0.0.1:{listener.getsockname()[1]}"
            with httpx.Client(base_url=url, headers={"Content-Type": "application/json"},
                              timeout=60, trust_env=False) as client:
                run(client)
        finally:
            server.should_exit = True
            thread.join()
