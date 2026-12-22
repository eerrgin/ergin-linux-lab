"""Unit tests for linux_env_report.py; run with python3 -m unittest."""
import unittest

from linux_env_report import parse_os_release_text


class ParseOsReleaseTests(unittest.TestCase):
    def test_parses_quoted_and_unquoted_values(self):
        result = parse_os_release_text(
            'NAME="Example Linux"\nID=example\nVERSION_ID="1.2"\n'
        )
        self.assertEqual(result["NAME"], "Example Linux")
        self.assertEqual(result["ID"], "example")
        self.assertEqual(result["VERSION_ID"], "1.2")

    def test_ignores_comments_and_blank_lines(self):
        result = parse_os_release_text('\n# comment\nNAME=Example\n')
        self.assertEqual(result, {"NAME": "Example"})

    def test_keeps_equals_inside_value(self):
        result = parse_os_release_text('BUILD_ID=stable=2026\n')
        self.assertEqual(result["BUILD_ID"], "stable=2026")

    def test_empty_input(self):
        self.assertEqual(parse_os_release_text(""), {})


if __name__ == "__main__":
    unittest.main()
