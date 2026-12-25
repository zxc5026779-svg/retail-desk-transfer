#!/bin/sh
set -eu
tests=${0%/*}
logs="$tests/../logs/verifier"
mkdir -p "$logs"
python -I "$tests/grade.py" result.json > "$logs/fields.json"
python -I -c 'import json, sys
report = json.load(open(sys.argv[1]))
print(report["score"] / report["total"])' "$logs/fields.json" > "$logs/reward.txt"
