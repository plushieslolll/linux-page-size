import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-page-size.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_input_boundaries(self):
        self.check(['256', '4 kB'], '', '1048576 bytes (1.000 MiB)')
        self.check(['16', '64KiB'], '', '1048576 bytes (1.000 MiB)')
        result = subprocess.run(
            [sys.executable, SCRIPT, *['16', '5KiB']], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')

    def test_json_lines(self):
        args = ['--jsonl', '3', '4KiB']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'pages': 3, 'page_bytes': 4096, 'total_bytes': 12288}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['16', '65536'], '', '1048576 bytes (1.000 MiB)')
        self.check(['16', '5000'], '', None)

if __name__ == '__main__':
    unittest.main()
