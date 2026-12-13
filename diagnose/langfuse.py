"""Чтение одного трейса из локального проекта Langfuse."""

import re
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from dotenv import dotenv_values

TRACE_ID = r"[0-9a-fA-F]{32}"


def trace_id(key: str, host: str, project: str) -> str:
    key = key.strip()
    if re.fullmatch(TRACE_ID, key):
        return key
    link = urlsplit(key)
    base = urlsplit(host)
    match = re.fullmatch(rf"/project/{re.escape(project)}/traces/({TRACE_ID})/?", link.path)
    if not match or (link.scheme, link.netloc) != (base.scheme, base.netloc):
        raise ValueError("Нужен ID или ссылка на трейс настроенного проекта Langfuse")
    return match[1]


def fetch(key: str, env_file: Path) -> dict:
    env = dotenv_values(env_file)
    host = (env.get("LANGFUSE_HOST") or "").rstrip("/")
    if not re.fullmatch(r"https?://(127\.0\.0\.1|localhost|\[::1\])(:[0-9]+)?", host):
        raise ValueError("Укажите локальный LANGFUSE_HOST")
    for prefix in ("LANGFUSE_AGENT_", "LANGFUSE_"):
        project, public, secret = (env.get(prefix + k) for k in ("PROJECT_ID", "PUBLIC_KEY", "SECRET_KEY"))
        if project and public and secret:
            break
    else:
        raise ValueError("В настройках Langfuse нужны ID проекта и оба ключа")
    ident = trace_id(key, host, project)
    try:
        response = httpx.get(f"{host}/api/public/traces/{ident}", auth=(public, secret),
                             timeout=10, trust_env=False, follow_redirects=False)
        row = response.raise_for_status().json()
    except httpx.HTTPError as exc:
        raise ValueError("Не удалось получить трейс из локального Langfuse") from exc
    if row.get("id") != ident or row.get("projectId") != project:
        raise ValueError("Langfuse вернул другой трейс или проект")
    if not isinstance(row.get("observations"), list):
        raise ValueError("В трейсе нет списка наблюдений")
    return {k: row.get(k) for k in ("id", "input", "output", "observations", "metadata", "release")}
