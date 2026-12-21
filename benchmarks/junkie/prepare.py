"""Код поиска Junkie из ревизии, указанной в full-02."""

import argparse
import subprocess
import sys
from pathlib import Path

from benchmarks.harness.common import sha256
from benchmarks.analysis.real_junkie import ARCHIVES, archive_bytes

COMMIT = "73638022aa5c53a38137cfa95ca4efa3eaba7026"
FILES = {
    "junkie/archive.py": "0aeb8b1cf8bc2b0b1c349a82f21281c21994a073875e47a7782f3c5ab07a982e",
    "junkie/openrouter.py": "28a1402b899bf78d9cfd8bb01b97d850da8f2377e585a8ee0e68a38b9cb6813e",
    "junkie/rules.py": "df4b481aba751f9c6ddda61a58fa50f21cd8c10af642d06f445243e8ffa4715b",
    "junkie/service.py": "dab7f70b06ecf4ce9d3a7cb363d8893e04adf24b1fbc165bc56a69467557fd8e",
    "junkie/prompts/choose.txt": "4666a30e57241ce98052bc71af73d80e591ba5cc91190a0287f2574fd2178142",
    "junkie/prompts/metadata.txt": "b5a4a4a8c7f4212c97257b9830390d3cd24acc90132c425add553ca616c45346",
    "junkie/prompts/query.txt": "f911342bbd087a546912bf1a5eacee24feceb1c82a5677a5a75bc5bf25cc4d57",
    "eval/ingestion/source_text.py": "15f69cd2e724984802c0241eb38dca0c755a3c7134fa7f37522a1fc31d992045",
}


def prepare(folder: Path, source: Path | None = None):
    for name, digest in FILES.items():
        if source is None:
            url = f"repos/qrvmil/junkie/contents/{name}?ref={COMMIT}"
            data = subprocess.check_output(
                ["gh", "api", url, "-H", "Accept: application/vnd.github.raw+json"], timeout=60
            )
        else:
            data = (source / name).read_bytes()
        if sha256(data) != digest:
            raise ValueError(f"Не совпал SHA-256 файла {name}")
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def load_code(source: Path, private: Path):
    # В импорт попадают только проверенные файлы. Не берём чужие __init__.py и кэш.
    prepare(private, source)
    for package in ("junkie", "eval", "eval/ingestion"):
        (private / package / "__init__.py").touch()
    sys.path.insert(0, str(private))
    try:
        from junkie import archive, service
    finally:
        sys.path.pop(0)
    return archive, service.Service


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--archives", action="store_true", help="скачать также архивы открытых запусков")
    args = parser.parse_args()
    prepare(args.folder)
    if args.archives:
        from .tool_replay import prepare as prepare_search

        prepare_search(args.folder / "full-01")
        for name in ARCHIVES:
            (args.folder / f"{name}.zip").write_bytes(archive_bytes(name, None))
