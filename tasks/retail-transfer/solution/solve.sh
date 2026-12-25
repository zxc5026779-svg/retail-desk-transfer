#!/bin/sh
set -eu
python -I - <<'PY'
import json
from pathlib import Path

latest = {}
for entry in json.loads(Path("movements.json").read_text()):
    key = entry["transfer"], entry["ticket"]
    if key not in latest or entry["rev"] > latest[key]["rev"]:
        latest[key] = entry

path = Path("result.json")
sheet = json.loads(path.read_text())
for transfer, row in sheet.items():
    if transfer == "TR-088":
        continue
    posted = [e for e in latest.values()
              if e["transfer"] == transfer and e["state"] == "POSTED"]
    sent = sum(e["units"] for e in posted if e["leg"] == "OUT")
    received = sum(e["units"] for e in posted if e["leg"] == "IN")
    status = "MATCH" if sent == received else "SHORT" if received < sent else "OVER"
    row.update(sent=sent, received=received, handover=status)

path.write_text(json.dumps(sheet, indent=2) + "\n")
PY
