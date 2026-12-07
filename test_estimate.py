"""Examples and boundary checks for the offline estimate."""
from decimal import Decimal
import subprocess
import sys
import unittest
from pathlib import Path

from estimate import estimate, RATES


class CostTest(unittest.TestCase):
    def test_workload(self):
        expected = {"haiku-4.5": "0.02", "sonnet-4.6": "0.06", "opus-4.6": "0.10"}
        self.assertEqual(set(RATES), set(expected))
        for model, amount in expected.items():
            with self.subTest(model=model):
                self.assertEqual(sum(estimate(model, 10_000, 2_000)), Decimal(amount))

    def test_components_and_repetitions(self):
        self.assertEqual(estimate("sonnet-4.6", 100, 20, 100),
                         (Decimal("0.03"), Decimal("0.03")))

    def test_no_rounding_per_request(self):
        self.assertEqual(sum(estimate("haiku-4.5", 1, 0, 10_000)), Decimal("0.01"))

    def test_zero(self):
        self.assertEqual(sum(estimate("opus-4.6", 0, 0)), 0)

    def test_invalid_values(self):
        for args in [(-1, 0, 1), (0, -1, 1), (0, 0, 0), (1.5, 1, 1), (True, 1, 1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                estimate("sonnet-4.6", *args)
        with self.assertRaises(ValueError):
            estimate("unlisted", 1, 2)

    def test_command_line(self):
        script = str(Path(__file__).with_name("estimate.py"))
        cmd = [sys.executable, script, "10000", "2000", "--requests"]
        run = subprocess.run(cmd + ["100"], capture_output=True, text=True, check=True)
        self.assertIn("6.000000", run.stdout)
        bad = subprocess.run(cmd + ["-5"], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 2)
        self.assertNotIn("Traceback", bad.stderr)


if __name__ == "__main__":
    unittest.main()
