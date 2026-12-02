import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from src.smoke import summarize

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "data/example/synthetic.csv"
EXPECTED = {"count": 3, "mean": 4.0, "min": 2.0, "max": 6.0}


class SmokeTests(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(summarize(SAMPLE), EXPECTED)

    def test_reject_nonfinite(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.csv"
            path.write_text("value\nnan\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "finite"):
                summarize(path)

    def test_cli_writes_json(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "out" / "smoke.json"
            subprocess.run([sys.executable, "src/smoke.py", "--input", str(SAMPLE),
                            "--output", str(output)], check=True, cwd=ROOT, capture_output=True)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8")), EXPECTED)
