#!/usr/bin/env python3
"""Bygger lägesbilden (laget.html) från en JSON-fil med siffror ur registret.

Användning:
    python -I scripts/bygg_laget.py data.json ut/laget.html [--mall assets/laget-mall.html]

Skriptet skriver ingen HTML själv: det lägger in datat i mallen. Det gör bilden
billig att bygga om vid varje körning och lika varje gång.

Datat (alla delar är valfria; det som saknas visas inte):
{
  "namn": "förnamn",                      "datum": "2026-12-21",   "valuta": "kr",
  "betala_14_dagar": {"summa": 0, "antal": 0},
  "avgifter_i_ar":   {"summa": 0, "antal": 0},     påminnelse- och inkassoavgifter i år
  "autopilot":       {"klara": 0, "av": 0},        återkommande räkningar med autogiro/e-faktura
  "tre_saker": [{"vad": "", "senast": "ÅÅÅÅ-MM-DD", "tid": "10 min"}],          högst tre
  "kommande":  [{"datum": "ÅÅÅÅ-MM-DD", "till": "", "belopp": 0,
                 "satt": "autogiro|e-faktura|manuell", "del": "privat|företag", "valuta": "kr"}],
  "manader":   [{"manad": "ÅÅÅÅ-MM", "in": 0, "ut": 0}],                         senaste sex visas
  "kategorier":[{"namn": "", "belopp": 0}],                                       åtta största visas
  "skulder":   [{"till": "", "belopp": 0, "brattom": true, "not": "", "valuta": "kr"}],
  "konton":    [{"namn": "Nordea ••4044", "land": "Sverige", "saldo": 0, "valuta": "kr", "per": "ÅÅÅÅ-MM-DD"}],
  "kartlaggning": {"lasta": 0, "av": 0}
}

Belopp är tal, inte text. Kontonummer skrivs maskerade ("••4044"). Skriptet vägrar
bygga om datat innehåller något som ser ut som ett personnummer, ett helt
kontonummer, ett kortnummer eller ett IBAN (exitkod 1).
"""
import argparse
import json
import os
import re
import sys

MONSTER = [
    ("personnummer", re.compile(r"\b(?:19|20)?\d{6}[-+ ]?\d{4}\b")),
    ("kortnummer", re.compile(r"\b(?:\d[ -]?){15,16}\b")),
    ("IBAN", re.compile(r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,7}\b")),
    ("kontonummer", re.compile(r"\b\d{4}[- ,]?\d{2}[ -]?\d{5,8}\b")),
    ("CPF", re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")),
]
TEXTFALT = ("namn", "vad", "till", "not", "tid", "land", "del")


def texter(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and k in TEXTFALT:
                yield k, v
            else:
                yield from texter(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from texter(v)


def kontrollera(data):
    fel = []
    if not isinstance(data, dict):
        return ["datat ska vara ett objekt"]
    for k, v in texter(data):
        for namn, rx in MONSTER:
            if rx.search(v):
                fel.append(f"fältet '{k}' innehåller något som ser ut som {namn}: maskera det")
    for lista, nyckel in (("kommande", "belopp"), ("kategorier", "belopp"), ("skulder", "belopp"),
                          ("konton", "saldo")):
        for rad in data.get(lista) or []:
            if not isinstance(rad.get(nyckel), (int, float)):
                fel.append(f"{lista}: '{nyckel}' ska vara ett tal")
    for rad in data.get("manader") or []:
        for n in ("in", "ut"):
            if not isinstance(rad.get(n, 0), (int, float)):
                fel.append(f"manader: '{n}' ska vara ett tal")
    if len(data.get("tre_saker") or []) > 3:
        fel.append("tre_saker: högst tre")
    return fel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("ut")
    ap.add_argument("--mall", default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                   "..", "assets", "laget-mall.html"))
    a = ap.parse_args()
    with open(a.data, encoding="utf-8") as f:
        data = json.load(f)
    fel = kontrollera(data)
    if fel:
        print("Lägesbilden byggdes inte:", *fel, sep="\n- ", file=sys.stderr)
        return 1
    with open(a.mall, encoding="utf-8") as f:
        mall = f.read()
    if "/*DATA*/" not in mall:
        print("Mallen saknar platsen /*DATA*/", file=sys.stderr)
        return 1
    # "</" får inte stå i en script-tagg; \u003c är samma tecken i JSON.
    js = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    os.makedirs(os.path.dirname(os.path.abspath(a.ut)), exist_ok=True)
    with open(a.ut, "w", encoding="utf-8") as f:
        f.write(mall.replace("/*DATA*/", js))
    print(f"Skrev {a.ut} ({len(data)} delar)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
