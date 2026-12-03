import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clicontract


HELP = """Usage:
  tool --json
  tool --quiet
"""


class CliContractTests(unittest.TestCase):
    def test_matching_snapshot_passes(self):
        old = clicontract.snapshot("tool", HELP, {"--json": "print json", "--quiet": "hide logs"})
        new = clicontract.snapshot("tool", HELP, {"--json": "print json", "--quiet": "hide logs"})
        report = clicontract.check(old, new)
        self.assertTrue(report["ok"])

    def test_changed_effect_fails(self):
        old = clicontract.snapshot("tool", HELP, {"--json": "print json", "--quiet": "hide logs"})
        new = clicontract.snapshot("tool", HELP, {"--json": "print yaml", "--quiet": "hide logs"})
        report = clicontract.check(old, new)
        self.assertFalse(report["ok"])
        self.assertEqual(report["changed"], ["--json"])

    def test_removed_flag_fails(self):
        old = clicontract.snapshot("tool", HELP, {"--json": "print json", "--quiet": "hide logs"})
        smaller = "Usage:\n  tool --json\n"
        new = clicontract.snapshot("tool", smaller, {"--json": "print json"})
        report = clicontract.check(old, new)
        self.assertEqual(report["missing"], ["--quiet"])

    def test_help_without_effects_rejected(self):
        with self.assertRaises(ValueError):
            clicontract.snapshot("tool", HELP, {"--json": "print json"})

    def test_help_without_flags_rejected(self):
        with self.assertRaises(ValueError):
            clicontract.snapshot("tool", "no flags here", {})


if __name__ == "__main__":
    unittest.main()
