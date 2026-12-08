"""The pinned v0.7.5 kit provides wide-row decode kernels up to round.max_rows (48)."""
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RoundRowsTest(unittest.TestCase):
    def test_supported_and_missing_kernel_sizes(self):
        line = next(line for line in (ROOT / "start.sh").read_text().splitlines()
                    if line.startswith('[[ -z "$ROUND_ROWS" ]] || {'))
        for value in ("", "15", "16", "17", "24", "32", "48", "49", "0", "garbage"):
            with self.subTest(value=value):
                result = subprocess.run(["bash", "-c", 'die() { exit 1; }; ROUND_ROWS=$1; ' + line, "test", value],
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode == 0, value in ("", "16", "17", "24", "32", "48"), result.stderr)


if __name__ == "__main__":
    unittest.main()
