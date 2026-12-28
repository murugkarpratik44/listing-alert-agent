"""Scheduled-run prompts must download plugin files from a full commit, never a branch."""
import re
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "listing-alert-agent"
RAW_URL = re.compile(r"raw\.githubusercontent\.com/[^/\s]+/[^/\s]+/([^/\s]+)/")


class SchedulingPins(unittest.TestCase):
    def test_raw_downloads_use_one_full_commit(self):
        refs = []
        for path in PLUGIN.rglob("*.md"):
            refs += RAW_URL.findall(path.read_text(encoding="utf-8"))
        self.assertTrue(refs, "no download address found; update this test if the download was removed")
        for ref in refs:
            self.assertRegex(ref, r"^[0-9a-f]{40}$")
        self.assertEqual(len(set(refs)), 1, "download addresses name different commits")


if __name__ == "__main__":
    unittest.main()
