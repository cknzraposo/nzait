"""Render the bundled synthetic directory fixture without writing outputs."""

import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tests" / "fixtures" / "directory.json"
INPUT_SCHEMA = ROOT / "schemas" / "fixture-input-v1.schema.json"
RECORD_SCHEMA = ROOT / "schemas" / "fixture-record-v1.schema.json"


class FixtureError(Exception):
    """A synthetic fixture cannot safely be rendered."""


def _validate(value: Any, schema: dict[str, Any], label: str) -> None:
    Draft202012Validator.check_schema(schema)
    if not Draft202012Validator(schema).is_valid(value):
        raise FixtureError(f"Invalid {label}; see the corresponding schema.")


def _text(value: str) -> str:
    normalized = " ".join(value.split())
    if not normalized or any(ord(char) < 32 or ord(char) == 127 for char in normalized):
        raise FixtureError("A fixture contains empty or invalid text.")
    return normalized


def _markdown_text(value: str) -> str:
    escaped = html.escape(value, quote=False)
    return re.sub(r"([\\`*_{}\[\]()#+.!|~-])", r"\\\1", escaped)


def render_fixture(
    document: dict[str, Any],
    input_schema: dict[str, Any],
    record_schema: dict[str, Any],
) -> dict[str, str]:
    """Validate fixtures before rendering a complete in-memory proposal."""
    _validate(document, input_schema, "fixture input")
    seen: set[str] = set()
    records: list[dict[str, str]] = []
    for row in document["records"]:
        record_id = row["id"]
        if record_id in seen:
            raise FixtureError("Fixture IDs must be unique.")
        seen.add(record_id)
        if row["status"] == "withdrawn":
            raise FixtureError("A fixture withdrawal requires human review.")
        if row["status"] == "draft":
            continue
        record = {
            "id": record_id,
            "title": _text(row["title"]),
            "summary": _text(row["summary"]),
        }
        _validate(record, record_schema, "public fixture record")
        records.append(record)

    records.sort(key=lambda record: record["id"])
    files: dict[str, str] = {}
    manifest = []
    for record in records:
        path = f'content/trainers/{record["id"]}.md'
        markdown = (
            f'---\nid: {record["id"]}\n---\n\n'
            "<!-- Generated file: direct edits may be overwritten. -->\n\n"
            f'# {_markdown_text(record["title"])}\n\n'
            f'{_markdown_text(record["summary"])}\n'
        )
        files[path] = markdown
        manifest.append(
            {
                "id": record["id"],
                "path": path,
                "sha256": hashlib.sha256(markdown.encode("utf-8")).hexdigest(),
            }
        )

    files["data/trainers.json"] = json.dumps(records, ensure_ascii=False, indent=2) + "\n"
    files["data/content-manifest.json"] = (
        json.dumps(
            {
                "version": 1,
                "source": "synthetic-fixture",
                "transformation": "fixture-v1",
                "validation": "passed",
                "records": manifest,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    )
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    try:
        document = json.loads(FIXTURE.read_text(encoding="utf-8"))
        input_schema = json.loads(INPUT_SCHEMA.read_text(encoding="utf-8"))
        record_schema = json.loads(RECORD_SCHEMA.read_text(encoding="utf-8"))
        files = render_fixture(document, input_schema, record_schema)
    except (OSError, UnicodeError, json.JSONDecodeError):
        print("Fixture dry run failed: fixture or schema could not be read.", file=sys.stderr)
        return 1
    except SchemaError:
        print("Fixture dry run failed: invalid fixture schema.", file=sys.stderr)
        return 1
    except FixtureError as error:
        print(f"Fixture dry run failed: {error}", file=sys.stderr)
        return 1
    print(json.dumps({"files": files}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
