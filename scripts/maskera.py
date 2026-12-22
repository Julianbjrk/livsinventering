#!/usr/bin/env python3
"""Maskera identifierare i textfiler innan de laddas upp eller citeras.

Användning:
    python -I maskera.py FIL [FIL ...]            # skriver maskerad fil över originalet, rapporterar träffar
    python -I maskera.py --check FIL [FIL ...]    # ändrar inget, returnerar exitkod 1 om något hittas
    python -I maskera.py --out MAPP FIL [...]     # skriver maskerade kopior till MAPP

Maskerar (behåller de fyra sista tecknen, ersätter resten med ••):
  - svenska personnummer: YYMMDD-XXXX, YYYYMMDD-XXXX, YYMMDDXXXX, YYYYMMDDXXXX (även samordningsnummer, dag+60)
  - IBAN (SE + 22 tecken, och andra länders format)
  - sifferföljder på 8 tecken eller fler, med eller utan mellanslag/bindestreck (konto-, kort-, försäkrings- och OCR-nummer)
  - kortnummer i grupper om fyra (1234 5678 9012 3456)
Lämnar: belopp (har decimaler eller "kr"), datum i ISO/svenskt format, årtal, telefonnummer med riktnummer-prefix 0 och högst 10 siffror lämnas också (de maskeras inte – telefonnummer hanteras av regeln "inga telefonnummer i registret" i stället).

Skriptet är medvetet överförsiktigt: hellre ett maskerat fakturanummer för mycket än ett kontonummer för lite.
"""
import argparse
import os
import re
import sys

PNR = re.compile(r"(?<!\d)(?:19|20)?\d{2}(?:0[1-9]|1[0-2])(?:[0-2]\d|3[01]|[6-8]\d|9[01])[-+]?\d{4}(?!\d)")
IBAN = re.compile(r"\b[A-Z]{2}\d{2}(?:[ ]?[A-Z0-9]{4}){3,7}(?:[ ]?[A-Z0-9]{1,4})?\b")
CARD_GROUPS = re.compile(r"(?<!\d)(?:\d{4}[ -]){3}\d{4}(?!\d)")
LONG_DIGITS = re.compile(r"(?<![\d,.])\d(?:[ -]?\d){7,}(?!\d|[,.]\d|\s?kr)")
AMOUNT = re.compile(r"\d[\d ]*[,.]\d{2}(?:\s?kr)?|\d[\d ]*\s?kr", re.IGNORECASE)
ISO_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
TIMESTAMP = re.compile(r"\b\d{4}-\d{2}-\d{2}T\d{2}:\d{2}")
# Bankgiro/plusgiro är mottagarens publika nummer och behövs i registret – lämnas när de står med sitt namn.
GIRO = re.compile(r"(?i)\b(?:bankgiro|bg|plusgiro|pg)[:\s]*\d{3,4}-\d{4}\b")


def mask_token(tok: str) -> str:
    digits = re.sub(r"\D", "", tok)
    if len(digits) < 4:
        return tok
    return "••" + digits[-4:]


def protect(text: str):
    """Byt ut belopp och datum mot platshållare så att de inte råkar maskeras."""
    keep = []

    def stash(m):
        keep.append(m.group(0))
        return f"\x00{len(keep) - 1}\x00"

    for rx in (TIMESTAMP, ISO_DATE, GIRO, AMOUNT):
        text = rx.sub(stash, text)
    return text, keep


def restore(text: str, keep):
    return re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))], text)


def mask_text(text: str):
    hits = 0
    text, keep = protect(text)

    def repl(m):
        nonlocal hits
        hits += 1
        return mask_token(m.group(0))

    for rx in (PNR, IBAN, CARD_GROUPS, LONG_DIGITS):
        text = rx.sub(repl, text)
    return restore(text, keep), hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--check", action="store_true", help="rapportera bara, ändra inget")
    ap.add_argument("--out", help="skriv maskerade kopior till denna mapp")
    args = ap.parse_args()

    total = 0
    for path in args.files:
        try:
            with open(path, encoding="utf-8", errors="replace") as f:
                raw = f.read()
        except OSError as e:
            print(f"{path}: kunde inte läsas ({e})", file=sys.stderr)
            continue
        masked, hits = mask_text(raw)
        total += hits
        print(f"{path}: {hits} träff(ar)")
        if args.check or hits == 0:
            continue
        target = path
        if args.out:
            os.makedirs(args.out, exist_ok=True)
            target = os.path.join(args.out, os.path.basename(path))
        with open(target, "w", encoding="utf-8") as f:
            f.write(masked)
    if args.check and total:
        sys.exit(1)


if __name__ == "__main__":
    main()
