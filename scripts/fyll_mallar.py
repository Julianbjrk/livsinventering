#!/usr/bin/env python3
"""Fyll triage-mallarnas platshållare från en JSON-fil och skriv färdiga prompter.

Användning:
    python -I fyll_mallar.py --mallar <skill>/assets/triage --varden varden.json --ut <mapp>

varden.json: {"NAMN": "…", "PARTNER": "…", "SHEET_ID": "…", …} – en nyckel per platshållare utan {{ }}.
Nycklar som saknas rapporteras och lämnas som {{NYCKEL}} i utdata, så att kontrollen i setup.md (grep på "{{")
fångar dem innan något schemaläggs. GEMENSAM_KONTEXT fylls automatiskt från gemensam-kontext.md.

Utdata: timme.md, dag.md, vecka.md, morgon.md, pengakoll.md i --ut, plus en rad per fil med antal ofyllda platshållare.
Exitkod 1 om någon platshållare är ofylld.
"""
import argparse
import json
import os
import re
import sys

PH = re.compile(r"\{\{([A-ZÅÄÖ0-9_]+)\}\}")
TIERS = ["timme", "dag", "vecka", "morgon", "pengakoll"]


def fill(text: str, values: dict):
    missing = set()

    def repl(m):
        key = m.group(1)
        if key in values and values[key] not in (None, ""):
            return str(values[key])
        missing.add(key)
        return m.group(0)

    return PH.sub(repl, text), missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mallar", required=True)
    ap.add_argument("--varden", required=True)
    ap.add_argument("--ut", required=True)
    args = ap.parse_args()

    with open(args.varden, encoding="utf-8") as f:
        values = json.load(f)

    with open(os.path.join(args.mallar, "gemensam-kontext.md"), encoding="utf-8") as f:
        shared, missing_shared = fill(f.read(), values)
    values = dict(values)
    values["GEMENSAM_KONTEXT"] = shared

    os.makedirs(args.ut, exist_ok=True)
    any_missing = False
    for tier in TIERS:
        with open(os.path.join(args.mallar, f"{tier}.md"), encoding="utf-8") as f:
            out, missing = fill(f.read(), values)
        missing |= missing_shared if tier in ("timme", "dag", "vecka") else set()
        with open(os.path.join(args.ut, f"{tier}.md"), "w", encoding="utf-8") as f:
            f.write(out)
        print(f"{tier}.md: {len(out)} tecken, {len(missing)} ofyllda" + (f" ({', '.join(sorted(missing))})" if missing else ""))
        any_missing |= bool(missing)
    sys.exit(1 if any_missing else 0)


if __name__ == "__main__":
    main()
