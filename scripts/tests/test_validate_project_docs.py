"""Unit tests for the offline documentation validator."""

import importlib.util
from pathlib import Path
import unittest

MODULE_PATH = Path(__file__).resolve().parents[1] / "validate_project_docs.py"
SPEC = importlib.util.spec_from_file_location("validate_project_docs", MODULE_PATH)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class MarkdownLinkParsingTests(unittest.TestCase):
    def test_relative_path_with_fragment_is_local(self):
        self.assertEqual(VALIDATOR.local_link_target("../guide.md#overview"), "../guide.md")

    def test_angle_bracket_path_is_supported(self):
        self.assertEqual(VALIDATOR.local_link_target("<../guide with spaces.md>"), "../guide with spaces.md")

    def test_percent_encoded_path_is_decoded(self):
        self.assertEqual(VALIDATOR.local_link_target("guide%20with%20spaces.md"), "guide with spaces.md")

    def test_external_links_are_ignored(self):
        for target in ("https://example.org/page", "mailto:hello@example.org", "//example.org/page"):
            with self.subTest(target=target):
                self.assertIsNone(VALIDATOR.local_link_target(target))

    def test_fragment_only_links_are_ignored(self):
        self.assertIsNone(VALIDATOR.local_link_target("#section"))

    def test_query_and_fragment_are_removed_from_local_path(self):
        self.assertEqual(VALIDATOR.local_link_target("guide.md?view=full#section"), "guide.md")

    def test_resolved_link_must_remain_inside_repository(self):
        root = Path("/repo").resolve()
        self.assertTrue(VALIDATOR.is_within_root(root / "docs" / "guide.md", root))
        self.assertFalse(VALIDATOR.is_within_root(root.parent / "outside.md", root))


    def test_symlink_target_must_resolve_inside_repository(self):
        import tempfile

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "repo"
            outside = Path(temporary) / "outside"
            root.mkdir()
            outside.mkdir()
            (root / "inside.md").write_text("inside", encoding="utf-8")
            (outside / "outside.md").write_text("outside", encoding="utf-8")
            (root / "inside-link.md").symlink_to(root / "inside.md")
            (root / "outside-link.md").symlink_to(outside / "outside.md")

            self.assertTrue(VALIDATOR.is_within_root(root / "inside-link.md", root))
            self.assertFalse(VALIDATOR.is_within_root(root / "outside-link.md", root))

    def test_code_examples_are_not_scanned(self):
        source = """A [real link](real.md).

```markdown
[example](missing-in-example.md)
```

Inline `[also an example](missing-inline.md)`.
"""
        scanned = VALIDATOR.markdown_without_code(source)
        self.assertIn("[real link](real.md)", scanned)
        self.assertNotIn("missing-in-example.md", scanned)
        self.assertNotIn("missing-inline.md", scanned)


if __name__ == "__main__":
    unittest.main()
