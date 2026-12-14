"""Run with uv run model/validate.py model/example.json."""
# /// script
# requires-python = ">=3.10"
# dependencies = ["jsonschema>=4.18,<5"]
# ///
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

SCHEMA = json.loads(Path(__file__).with_name("schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(SCHEMA)
validator = Draft202012Validator(SCHEMA)
LINKS = {
    "domains": "domain", "problem": "problem", "pattern": "pattern",
    "hypothesis": "hypothesis", "fix": "fix", "proposal": "proposal",
    "fromProposal": "proposal", "toProposal": "proposal", "trial": "trial",
    "target": None,
}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key}")
        result[key] = value
    return result


def validate(graph):
    validator.validate(graph)
    records = graph["records"]
    for key, record in records.items():
        for field, expected in LINKS.items():
            if field not in record:
                continue
            targets = record[field] if field == "domains" else [record[field]]
            for target in targets:
                if target == key or target not in records:
                    raise ValueError(f"{key}.{field} invalid reference {target}")
                if expected and records[target]["kind"] != expected:
                    raise ValueError(f"{key}.{field} expected {expected}, got {target}")
        if record["kind"] == "transfer" and record["fromProposal"] == record["toProposal"]:
            raise ValueError(f"{key} needs two distinct proposals")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Provide one graph JSON file")
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"), object_pairs_hook=unique)
    validate(data)
    print(f"Valid {data['mode']} graph with {len(data['records'])} records")
