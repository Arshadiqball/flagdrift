"""A CLI snapshot is kept only when documented flags still have the same effect."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['clicontract']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import clicontract

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, effect):
    old = clicontract.snapshot("lease", "usage --date", {"--date": "show"})
    new = clicontract.snapshot("lease", "usage --date", {"--date": effect})
    report = clicontract.check(old, new)
    if not report["ok"]:
        return _refuse("drift")
    return _keep(directory, "stable")
