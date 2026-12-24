"""Check documentation structure, not behavioral correctness or formal proofs."""
import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    data = json.loads((ROOT / "docs/contracts.json").read_text())
    if data["schema_version"] != 1:
        raise SystemExit("Unsupported contract schema")
    functions = {
        node.name: node for node in ast.parse(
            (ROOT / "reflex.py").read_text()
        ).body if isinstance(node, ast.FunctionDef)
    }
    intent = (ROOT / "docs/INTENT.md").read_text()
    seen = set()
    for contract in data["contracts"]:
        key = contract["id"]
        if key in seen or key not in intent:
            raise SystemExit(f"Duplicate or undocumented contract: {key}")
        seen.add(key)
        node = functions.get(contract["function"])
        if node is None or not ast.get_docstring(node):
            raise SystemExit(f"Missing documented function: {key}")
        if not contract["property"].strip():
            raise SystemExit(f"Empty property: {key}")
    print(f"{len(seen)} contracts checked for documentation consistency")


if __name__ == "__main__":
    main()
