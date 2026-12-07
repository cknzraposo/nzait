import contextlib
import copy
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import fixture_dry_run


class FixtureDryRunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads(fixture_dry_run.FIXTURE.read_text(encoding="utf-8"))
        cls.input_schema = json.loads(
            fixture_dry_run.INPUT_SCHEMA.read_text(encoding="utf-8")
        )
        cls.record_schema = json.loads(
            fixture_dry_run.RECORD_SCHEMA.read_text(encoding="utf-8")
        )

    def render(self, fixture):
        return fixture_dry_run.render_fixture(
            fixture, self.input_schema, self.record_schema
        )

    def test_only_approved_allowlisted_data_reaches_outputs(self):
        files = self.render(self.fixture)
        records = json.loads(files["data/trainers.json"])
        self.assertEqual(
            records,
            [{
                "id": "fixture-001",
                "title": "Example AI workshop",
                "summary": "A synthetic example of an introductory AI workshop.",
            }],
        )
        markdown = files["content/trainers/fixture-001.md"]
        self.assertIn("Generated file: direct edits may be overwritten", markdown)
        self.assertIn(records[0]["title"], markdown)
        self.assertNotIn("Synthetic private fixture", json.dumps(files))
        self.assertNotIn("fixture-002", json.dumps(files))
        manifest = json.loads(files["data/content-manifest.json"])
        self.assertEqual(manifest["records"][0]["id"], records[0]["id"])
        self.assertEqual(manifest["records"][0]["path"], "content/trainers/fixture-001.md")
        self.assertEqual(
            manifest["records"][0]["sha256"],
            hashlib.sha256(markdown.encode("utf-8")).hexdigest(),
        )

    def test_reordering_is_deterministic_and_changed_field_changes_output(self):
        fixture = copy.deepcopy(self.fixture)
        fixture["records"].append({
            "id": "fixture-003",
            "title": "Another example",
            "summary": "More synthetic text.",
            "status": "approved-public",
        })
        first = self.render(fixture)
        fixture["records"].reverse()
        self.assertEqual(first, self.render(fixture))
        fixture["records"][0]["summary"] = "Changed synthetic text."
        changed = self.render(fixture)
        self.assertNotEqual(first["data/trainers.json"], changed["data/trainers.json"])
        self.assertNotEqual(
            first["content/trainers/fixture-003.md"],
            changed["content/trainers/fixture-003.md"],
        )
        self.assertEqual(
            first["content/trainers/fixture-001.md"],
            changed["content/trainers/fixture-001.md"],
        )

    def test_duplicate_ids_are_rejected_even_for_drafts(self):
        fixture = copy.deepcopy(self.fixture)
        fixture["records"][1]["id"] = fixture["records"][0]["id"]
        with self.assertRaisesRegex(fixture_dry_run.FixtureError, "unique"):
            self.render(fixture)

    def test_invalid_ids_and_statuses_fail_closed(self):
        for field, value in [
            ("id", "fixture-001\n"),
            ("id", "fixture-../private"),
            ("status", "unknown"),
            ("summary", "  \n "),
        ]:
            with self.subTest(field=field, value=value):
                fixture = copy.deepcopy(self.fixture)
                fixture["records"][0][field] = value
                with self.assertRaises(fixture_dry_run.FixtureError):
                    self.render(fixture)

    def test_withdrawal_requires_review_without_rendering(self):
        fixture = copy.deepcopy(self.fixture)
        fixture["records"][0]["status"] = "withdrawn"
        with self.assertRaisesRegex(fixture_dry_run.FixtureError, "human review"):
            self.render(fixture)

    def test_source_text_is_not_interpreted_as_markdown_or_html(self):
        fixture = copy.deepcopy(self.fixture)
        fixture["records"][0]["title"] = "[click](javascript:alert)"
        fixture["records"][0]["summary"] = "<script>alert(1)</script>"
        markdown = self.render(fixture)["content/trainers/fixture-001.md"]
        self.assertIn(r"\[click\]\(javascript:alert\)", markdown)
        self.assertIn("&lt;script&gt;", markdown)
        self.assertNotIn("<script>", markdown)

    def test_failed_read_emits_no_report_and_does_not_modify_approved_content(self):
        with tempfile.TemporaryDirectory() as directory:
            approved = Path(directory) / "approved.txt"
            approved.write_text("last approved content", encoding="utf-8")
            output, errors = io.StringIO(), io.StringIO()
            with (
                mock.patch.object(fixture_dry_run, "FIXTURE", Path(directory) / "missing"),
                mock.patch("sys.argv", ["fixture_dry_run.py"]),
                contextlib.redirect_stdout(output),
                contextlib.redirect_stderr(errors),
            ):
                result = fixture_dry_run.main()
            self.assertEqual(result, 1)
            self.assertEqual(output.getvalue(), "")
            self.assertIn("could not be read", errors.getvalue())
            self.assertEqual(approved.read_text(encoding="utf-8"), "last approved content")


if __name__ == "__main__":
    unittest.main()
