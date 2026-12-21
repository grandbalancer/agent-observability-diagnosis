"""Dev 1.5. Чистый запуск и повтор с подстановкой выполняет прежний JunkieRef."""
from pathlib import Path

from .agent import JunkieRef
from .common import sha256, text_sha256


STEPS = {"P12": "build_parse_prompt", "M13": "parse_query", "M14": "parse_query",
         "M15": "parse_query", "T12": "search_documents"}


class DevAgent(JunkieRef):
    def __init__(self, corpus):
        super().__init__(corpus)
        self.version = sha256((self.version + text_sha256(Path(__file__))).encode())[:40]

    def run(self, request, faults=(), *, overrides=None, _skip_faults=(), **options):
        values = dict(overrides or {})
        # В этом срезе портим выход ровно одного шага и заново выполняем его потребителей.
        if faults:
            fault, = faults
            step = STEPS[fault]
            if step not in values and step not in _skip_faults:
                trace, _ = super().run(request, overrides=values)
                output = trace["spans"][step]["output"]
                if fault == "P12":
                    # В ключе кэша есть сессия, но нет номера хода.
                    previous = next(t for t in reversed(request["context"]) if t["role"] == "user")
                    output["query"] = previous["content"]
                elif fault == "M13":
                    output["filters"]["format"] = "pdf"
                elif fault == "M14":
                    output["filters"]["source_type"] = "url"
                elif fault == "M15":
                    output["search_text"] = "документ под названием " + output["search_text"]
                elif fault == "T12":
                    # После переноса каталога в кэше инструмента остались старые пути.
                    for row in output["results"]:
                        row["source"] = "archive/" + row["title"]
                values[step] = output
        return super().run(request, overrides=values, **options)
