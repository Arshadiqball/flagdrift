"""clicontract — fail when help text and flag behavior diverge."""
from __future__ import annotations

import re


def snapshot(name: str, help_text: str, effects: dict[str, str]) -> dict:
    if not name.strip() or not help_text.strip():
        raise ValueError("name and help_text required")
    flags = set(re.findall(r"--[a-z0-9]+", help_text))
    if not flags:
        raise ValueError("help text must document flags")
    missing = sorted(flags - set(effects))
    if missing:
        raise ValueError("effects missing for " + ", ".join(missing))
    extra = sorted(set(effects) - flags)
    if extra:
        raise ValueError("undocumented effects " + ", ".join(extra))
    return {"name": name, "help": help_text, "effects": dict(effects)}


def check(old: dict, new: dict) -> dict:
    missing = sorted(set(old["effects"]) - set(new["effects"]))
    changed = sorted(flag for flag, effect in old["effects"].items() if new["effects"].get(flag) not in (None, effect))
    return {"ok": not missing and not changed, "missing": missing, "changed": changed}
