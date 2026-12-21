"""Подготовка .env для локального Langfuse и проверка двух проектов."""

import argparse
import secrets
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from dotenv import dotenv_values, set_key

ROOT = Path(__file__).resolve().parents[2]
ENV = ROOT / ".env"


def prepare_env() -> None:
    """Дописать недостающие настройки, сохранив ключи ранее созданного стенда."""
    ENV.touch(mode=0o600, exist_ok=True)
    ENV.chmod(0o600)
    current = dotenv_values(ENV)
    for name, value in dotenv_values(ROOT / ".env.example").items():
        if not name.startswith("LANGFUSE_") or current.get(name):
            continue
        if not value:
            prefix = ""
            if name.endswith("_PUBLIC_KEY"):
                prefix = "pk-lf-"
            elif name.endswith("_SECRET_KEY"):
                prefix = "sk-lf-"
            value = prefix + secrets.token_hex(32)
        set_key(ENV, name, value, quote_mode="never")
    print("Настройки Langfuse сохранены в локальном .env")


def check_project(client: httpx.Client, project: str) -> None:
    """Прочитать только что записанное значение, исключив старый результат."""
    trace_id = f"check-{project}"
    event_id = secrets.token_hex(16)
    event = {
        "id": event_id,
        "type": "trace-create",
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "body": {
            "id": trace_id,
            "name": "kt4-connection-check",
            "sessionId": "kt4-connection-check",
            "tags": ["setup"],
            "input": {"synthetic": True},
            "output": {"received": event_id},
        },
    }
    result = client.post("ingestion", json={"batch": [event]}).raise_for_status().json()
    if result["errors"] or len(result["successes"]) != 1:
        raise RuntimeError(f"{project} не принял тестовый трейс")
    trace = client.get(f"traces/{trace_id}").raise_for_status().json()
    if trace["projectId"] != project or trace["output"] != event["body"]["output"]:
        raise RuntimeError(f"Данные в {project} не совпали с отправленными")
    client.get("v2/prompts", params={"limit": 1}).raise_for_status()
    print(f"{project} OK  {client.base_url.join(trace['htmlPath'])}")


def check() -> None:
    env = {k: v for k, v in dotenv_values(ENV).items() if v}
    host = env["LANGFUSE_HOST"]
    if urlsplit(host).hostname not in {"127.0.0.1", "localhost", "::1"}:
        raise ValueError("Для проверки нужен локальный адрес Langfuse")
    for prefix in ("LANGFUSE_", "LANGFUSE_AGENT_"):
        auth = (env[prefix + "PUBLIC_KEY"], env[prefix + "SECRET_KEY"])
        with httpx.Client(
            base_url=f"{host}/api/public/", auth=auth, trust_env=False
        ) as client:
            check_project(client, env[prefix + "PROJECT_ID"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="проверить запись и чтение"
    )
    if parser.parse_args().check:
        check()
    else:
        prepare_env()
