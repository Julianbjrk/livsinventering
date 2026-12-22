#!/bin/sh
# Bygger dist/livsinventering.skill (en zip med mappen livsinventering/) från repots filer.
set -e
rot="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
mkdir -p "$tmp/livsinventering" "$rot/dist"
for d in SKILL.md VERSION assets references scripts; do cp -r "$rot/$d" "$tmp/livsinventering/"; done
rm -f "$rot/dist/livsinventering.skill"
(cd "$tmp" && zip -qr "$rot/dist/livsinventering.skill" livsinventering -x "*__pycache__*" "*.DS_Store")
rm -rf "$tmp"
echo "Skrev dist/livsinventering.skill"
