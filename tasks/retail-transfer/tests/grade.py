"""Grade the fixed Retail Desk transfer handover sample with Python 3.12."""

import json
import sys
from pathlib import Path


LOCKED = "TR-088"
TOTAL = 9
REFERENCE = json.loads(Path(__file__).with_name("reference.json").read_text("utf-8"))


def unique_keys(pairs):
    row = {}
    for key, value in pairs:
        if key in row:
            raise ValueError("duplicate key")
        row[key] = value
    return row


def reject_constant(token):
    # Python's decoder otherwise accepts non-JSON numbers such as NaN.
    raise ValueError(token)


def grade(sheet):
    if not isinstance(sheet, dict) or sheet.keys() != REFERENCE.keys():
        return 0, ["structure"]

    errors = []
    for transfer, expected in REFERENCE.items():
        row = sheet[transfer]
        if not isinstance(row, dict) or row.keys() != expected.keys():
            return 0, [f"{transfer}.structure"]
        for field, target in expected.items():
            value = row[field]
            path = f"{transfer}.{field}"
            if isinstance(value, (dict, list)):
                return 0, [path]
            # JSON true and 1.0 must never count as the integer 1.
            if type(value) is not type(target) or value != target:
                if transfer == LOCKED:
                    return 0, [path]
                errors.append(path)
    return TOTAL - len(errors), errors


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python grade.py agent/result.json")
    try:
        sheet = json.loads(
            Path(sys.argv[1]).read_text("utf-8-sig"),
            object_pairs_hook=unique_keys,
            parse_constant=reject_constant,
        )
    except (OSError, ValueError, RecursionError):
        score, errors = 0, ["invalid_input"]
    else:
        score, errors = grade(sheet)
    print(json.dumps({"score": score, "total": TOTAL, "errors": errors}))


if __name__ == "__main__":
    main()
