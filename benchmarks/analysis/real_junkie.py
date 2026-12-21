"""Проверка переноса правил на публичные поисковые трейсы Junkie."""
import argparse
import base64
import csv
import io
import json
import shutil
import subprocess
from pathlib import Path
from zipfile import ZipFile

from benchmarks.harness.adapters.junkie_claims import supported
from benchmarks.harness.adapters.junkie_live import JunkieLive, import_trace
from benchmarks.harness.common import AGENT_EVAL, jsonl, sha256, text_sha256
from benchmarks.harness.diagnosis import analyze
from benchmarks.harness.evidence import verify_citation
from benchmarks.harness.score import valid_report

DATA = Path(__file__).with_name("junkie")
REVISION = "2c5fe70bb4b7d8c52d50d105794cf3d1f48dbcd6"
ARCHIVES = {
    "full-01": "47038b81f6eda1e5c72b935c14f1f7ac1a3386f549d2291731b957b4abd8c281",
    "full-02": "2589094c893b6cb75a6185d93560a652378975a1b7de61ba2a1bfddb7b874eb2",
}
# Порядок определяет слепые номера J01..J10. В одном архиве один запуск на каждый ID.
SAMPLE = ["02/E39", "02/E124", "01/E114", "02/E77", "02/E16",
          "02/E84", "01/E118", "02/E81", "02/E116", "02/E20"]
DOCUMENTS = AGENT_EVAL / "documents.jsonl"
SOURCE_HASH = "cc2153ac5a173f29b05c5dda495f06666a755d35844d7ab83ac22cddf0505db7"


def archive_bytes(name, folder):
    if folder:
        data = (folder / f"{name}.zip").read_bytes()
    else:
        url = f"repos/qrvmil/junkie/contents/kt3/results/{name}.zip?ref={REVISION}"
        gh = shutil.which("gh")
        if gh is None:
            raise RuntimeError("Для загрузки нужен GitHub CLI. Можно указать --archives с двумя ZIP")
        result = json.loads(subprocess.check_output([gh, "api", url], timeout=60))
        data = base64.b64decode(result["content"])
    if sha256(data) != ARCHIVES[name]:
        raise ValueError(f"Не совпал SHA-256 архива {name}")
    return data


def import_sample(folder):
    traces = {}
    for name in ARCHIVES:
        prefix = name.removeprefix("full-") + "/"
        with ZipFile(io.BytesIO(archive_bytes(name, folder))) as archive:
            run = json.loads(archive.read("junkie/run.json"))
            sessions = {}
            for row in map(json.loads, archive.read("junkie/cases.jsonl").splitlines()):
                if prefix + row["id"] in SAMPLE and row["fixture_id"] == "base":
                    sessions[row["id"]] = {k: row[k] for k in ("query", "user_id", "now", "timezone", "context")}
            for row in map(json.loads, archive.read("junkie/search.jsonl").splitlines()):
                key = prefix + row["id"]
                if key in SAMPLE:
                    traces[key] = import_trace(row, sessions[row["id"]], run)
            # Оценщик нужен только для проверки отбора, его поля не покидают эту функцию.
            cases = json.loads(archive.read("junkie/report.json"))["cases"]
            for key in SAMPLE:
                if not key.startswith(prefix):
                    continue
                case = cases[key.split("/")[1]]
                if not any(case[section][metric]["value"] == 0 for section, metric in (
                        ("metrics", "ActionAccuracy"), ("metrics", "HitRate@5"), ("checks", "ParsedQuery"))):
                    raise ValueError(f"В {key} нет заявленного сбоя")
    return [traces[key] for key in SAMPLE]


def diagnose(trace):
    adapter = JunkieLive(trace)
    report = analyze(trace["trace_id"], "", adapter, mode="service")
    artifact = {"trace": trace, "source_manifest": adapter.read_source()}
    if not valid_report(report) or report["replay_count"] or report["cost_usd"]:
        raise ValueError(f"Ошибка разбора {trace['trace_id']}")
    if not all(verify_citation(artifact, ref) for ref in report["citations"]):
        raise ValueError(f"Не проверяется ссылка в {trace['trace_id']}")
    if report["findings"] and not supported(report, artifact):
        raise ValueError(f"Не доказана причина в {trace['trace_id']}")
    return report


INSTRUCTIONS = """# Поиск в архиве

Разберите каждый случай самостоятельно. Не ищите исходный запуск и не обсуждайте решения до сдачи.
В `answers.csv` впишите вид сбоя, первый неверный шаг при верном входе, поле карточки и его значение.
В последней колонке укажите, чего не хватило для проверки. Сохраните CSV в UTF-8.

| Вид | Как определить шаг |
|---|---|
| model | Модель неверно разобрала запрос (parse_query), выбрала файл (choose) или извлекла метаданные при загрузке (metadata). |
| tool | Вызов search_documents или get_document завершился ошибкой или нарушил условия при верных данных индекса. |
| retrieval | Индекс или ранжирование (search_documents.rank) пропустили подходящий документ. |
| prompt | Данные исказились при подготовке входа модели (build_parse_prompt или build_answer_prompt). |
| none | Есть основания считать итог верным. Для шага укажите none. |
| unresolved | Нельзя обосновать выбор первого шага. Для шага укажите unknown. |

Каталог в `catalog.csv` содержит имена и свойства доступных для поиска документов из источника.
Снимок индекса отсутствует. В каждом случае search_documents прочитал все ID из каталога
в порядке строк. Это порядок чтения документов, по нему нельзя судить об их месте в выдаче.
Для выбора файла (choose) названия кандидатов можно найти в каталоге по ID.
Поле `parsed_query` содержит сохранённые параметры поиска, `final` содержит итог для пользователя.
Отсутствие поля в карточке означает, что оно недоступно для проверки.
"""


def card_text(card_id, trace, catalog_ids):
    fields = {"query": trace["session"]["query"], "context": trace["session"]["context"],
              "now": trace["metadata"]["now"]}
    for name in sorted(trace["spans"], key=JunkieLive.description.steps.index):
        span = trace["spans"][name]
        if "attempts" in span["metadata"]:
            for i, call in enumerate(span["metadata"]["attempts"], 1):
                data = call
                if name == "search_documents":
                    if call["read_doc_ids"] != catalog_ids:
                        raise ValueError("Список прочитанных ID расходится с описанием карточки")
                    data = {"input": call["input"], "status": call["status"]}
                fields[f"{name}[{i}]"] = data
        else:
            for key in ("input", "output"):
                if key in span:
                    fields[f"{name}.{key}"] = span[key]
    fields["parsed_query"] = trace["parsed_query"]
    fields["final"] = trace["final"]
    lines = [f"## {card_id}", "", "| Поле | Значение |", "|---|---|"]
    for name, value in fields.items():
        lines.append(f"|`{name}`|`{json.dumps(value, ensure_ascii=False)}`|")
    return "\n".join(lines) + "\n"


def write_cards(folder, traces):
    folder.mkdir()
    cards = [INSTRUCTIONS]
    owner = traces[0]["metadata"]["user_id"]
    docs = [d for d in jsonl(DOCUMENTS) if d["owner_id"] == owner and d["searchable"]]
    catalog_ids = [d["doc_id"] for d in docs]
    with (folder / "answers.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["card_id", "failure_type", "root_step", "evidence", "missing"])
        for pos, trace in enumerate(traces, 1):
            card_id = f"J{pos:02}"
            writer.writerow([card_id, "", "", "", ""])
            cards.append(card_text(card_id, trace, catalog_ids))
    with (folder / "cards.md").open("x", encoding="utf-8", newline="\n") as file:
        file.write("\n".join(cards))
    with (folder / "catalog.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["doc_id", "filename", "format", "source_type", "uploaded_at"])
        for doc in docs:
            writer.writerow([doc["doc_id"], Path(doc["path"]).name, doc["format"],
                             doc["source_type"], doc["uploaded_at"]])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--archives", type=Path, help="папка с full-01.zip и full-02.zip")
    group.add_argument("--download", action="store_true", help="читать архивы через gh api")
    parser.add_argument("--out", type=Path, help="новая папка для отчётов и карточек")
    args = parser.parse_args()
    if text_sha256(DOCUMENTS) != SOURCE_HASH:
        parser.error("Изменился манифест документов")
    traces = import_sample(args.archives) if args.archives or args.download else jsonl(DATA / "traces.jsonl")
    reports = [diagnose(trace) for trace in traces]
    for i, (key, report) in enumerate(zip(SAMPLE, reports, strict=True), 1):
        print(f"J{i:02}", key, report["status"], report["failure_type"], report["root_step"])
    if args.out:
        save_results(args.out, traces, reports)
    else:
        check_results(traces, reports)


def save_results(folder, traces, reports):
    folder.mkdir(parents=True)
    for name, rows in (("traces", traces), ("predictions", reports)):
        with (folder / f"{name}.jsonl").open("w", encoding="utf-8", newline="\n") as file:
            for row in rows:
                print(json.dumps(row, ensure_ascii=False), file=file)
    for participant in ("P3", "P4"):
        write_cards(folder / participant, traces)


def check_results(traces, reports):
    if traces != jsonl(DATA / "traces.jsonl"):
        raise ValueError("Входы расходятся с сохранёнными трейсами")
    for a, b in zip(reports, jsonl(DATA / "predictions.jsonl"), strict=True):
        for key in ("trace_id", "status", "failure_type", "root_step", "findings", "citations", "missing", "termination"):
            if a[key] != b[key]:
                raise ValueError(f"Расхождение {a['trace_id']}, поле {key}")


if __name__ == "__main__":
    main()
