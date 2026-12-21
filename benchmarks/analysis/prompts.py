"""Синхронизация локальных промптов с двумя проектами Langfuse."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from dotenv import dotenv_values

from benchmarks.harness.common import ROOT, prompt, write_json

VERSIONS = Path(__file__).with_name("prompt-versions.json")
PROJECTS = {"LANGFUSE_": ("diagnose", "reference", "archive_reference", "archive_selection"), "LANGFUSE_AGENT_": ("parse", "answer")}


def latest(client, name):
    response = client.get(f"v2/prompts/{name}", params={"label": "latest"})
    if response.status_code == 404:
        return None
    return response.raise_for_status().json()


def matches(remote, local) -> bool:
    return (remote is not None and remote["prompt"] == local["text"]
            and (remote["config"] or {}).get("sha256") == local["sha256"]
            and {"latest", "production"}.issubset(remote["labels"]))


def prompt_version(client, name, check) -> dict[str, int | str]:
    local = prompt(name)
    remote = latest(client, name)
    if not matches(remote, local) and not check:
        # Langfuse сам присваивает новой версии метку latest.
        body = {"name": name, "type": "text", "prompt": local["text"],
                "config": {"sha256": local["sha256"]}, "labels": ["production"]}
        client.post("v2/prompts", json=body).raise_for_status()
        remote = latest(client, name)
    if not matches(remote, local):
        raise ValueError(f"{name}. В Langfuse нет версии с нужным текстом, SHA-256 и обеими метками")
    return {"sha256": local["sha256"], "version": remote["version"]}


def sync(*, check=False) -> dict[str, dict]:
    """В режиме проверки только читаем Langfuse и сверяем номера версий с файлом."""
    env = {key: value for key, value in dotenv_values(ROOT / ".env").items() if value}
    host = env["LANGFUSE_HOST"]
    if urlsplit(host).hostname not in {"127.0.0.1", "localhost", "::1"}:
        raise ValueError("Для синхронизации нужен локальный адрес Langfuse")
    versions = {}
    for prefix, names in PROJECTS.items():
        auth = (env[prefix + "PUBLIC_KEY"], env[prefix + "SECRET_KEY"])
        with httpx.Client(base_url=f"{host}/api/public/", auth=auth, trust_env=False) as client:
            projects = client.get("projects").raise_for_status().json()["data"]
            if [p["id"] for p in projects] != [env[prefix + "PROJECT_ID"]]:
                raise ValueError(f"Ключи не соответствуют проекту {env[prefix + 'PROJECT_ID']}")
            for name in names:
                versions[name] = prompt_version(client, name, check)
    saved = json.loads(VERSIONS.read_text(encoding="utf-8")) if VERSIONS.exists() else None
    if saved != versions:
        if check:
            raise ValueError(f"{VERSIONS.name} отсутствует или расходится с Langfuse")
        write_json(VERSIONS, versions)
    return versions


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="проверить версии без записи")
    args = parser.parse_args()
    try:
        for name, item in sync(check=args.check).items():
            print(f"{name} v{item['version']}  {item['sha256']}")
    except (httpx.HTTPError, OSError, KeyError, ValueError) as exc:
        parser.error(str(exc))
