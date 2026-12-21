"""Чтение одного трейса из проекта Langfuse, выбранного при настройке сервиса."""

import re
from pathlib import Path
from urllib.parse import quote, urlsplit

import httpx
from dotenv import dotenv_values
from .common import TraceUnavailable

TRACE_ID = r"[A-Za-z0-9_][A-Za-z0-9_.-]*"


def trace_id(key: str, host: str, project: str) -> str:
    key = key.strip()
    if re.fullmatch(TRACE_ID, key):
        return key
    link, base = urlsplit(key), urlsplit(host)
    path = re.escape(base.path.rstrip("/") + "/project/" + project)
    match = re.fullmatch(rf"{path}/traces/({TRACE_ID})/?", link.path)
    if not match or (link.scheme, link.netloc) != (base.scheme, base.netloc):
        raise ValueError("Нужен ID или ссылка на трейс настроенного проекта Langfuse")
    return match[1]


def settings(env_file):
    env = dotenv_values(env_file)
    host = (env.get("LANGFUSE_HOST") or env.get("LANGFUSE_BASE_URL") or "").rstrip("/")
    url = urlsplit(host)
    local = url.hostname in {"127.0.0.1", "localhost", "::1"}
    if (not url.hostname or url.username is not None or url.fragment or url.query
            or not (url.scheme == "https" or local and url.scheme == "http")):
        raise ValueError("Укажите адрес Langfuse по HTTPS или локальный HTTP")
    for prefix in ("LANGFUSE_AGENT_", "LANGFUSE_"):
        project, public, secret = (env.get(prefix + k) for k in ("PROJECT_ID", "PUBLIC_KEY", "SECRET_KEY"))
        if project and public and secret:
            break
    else:
        raise ValueError("В настройках Langfuse нужны ID проекта и оба ключа")
    return host, project, (public, secret)


def trace_url(key: str, env_file: Path) -> str:
    host, project, _ = settings(env_file)
    ident = trace_id(key, host, project)
    return f"{host}/project/{quote(project, safe='')}/traces/{ident}"


def fetch(key: str, env_file: Path) -> dict:
    host, project, auth = settings(env_file)
    ident = trace_id(key, host, project)
    try:
        response = httpx.get(f"{host}/api/public/traces/{ident}", auth=auth,
                             timeout=10, trust_env=False, follow_redirects=False)
        row = response.raise_for_status().json()
    except (httpx.HTTPError, ValueError) as exc:
        raise TraceUnavailable("Не удалось получить трейс из Langfuse. Проверьте ID и доступ к проекту.") from exc
    if not isinstance(row, dict) or row.get("id") != ident or row.get("projectId") != project:
        raise ValueError("Langfuse вернул другой трейс или проект")
    return row
