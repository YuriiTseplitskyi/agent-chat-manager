"""Run: python -m unittest discover tests"""
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills/chat-manager/scripts/mailbox.py"


class Mailbox(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name) / "data"

    def run_cmd(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), "--dir", str(self.dir), *args],
                              capture_output=True, text=True, encoding="utf-8", timeout=60)

    def test_report_is_read_once_and_archived(self):
        self.assertEqual(self.run_cmd("report", "APP-1", "--status", "done", "--text", "42 rows, тест").returncode, 0)
        first = self.run_cmd("read")
        self.assertIn("status: done", first.stdout)
        self.assertIn("42 rows, тест", first.stdout)
        self.assertIn("0 report(s) read", self.run_cmd("read").stdout)
        self.assertEqual(len(list((self.dir / "archive").glob("*.md"))), 1)

    def test_two_reports_of_one_task_are_both_kept(self):
        for text in ("first", "second"):
            self.run_cmd("report", "APP-1", "--status", "question", "--text", text)
        out = self.run_cmd("read").stdout
        self.assertLess(out.index("first"), out.index("second"))

    def test_missed_deadline_wakes_the_manager(self):
        self.run_cmd("expect", "APP-2", "--hours", "0.0001", "--note", "export")
        out = self.run_cmd("wait", "--interval", "1", "--timeout", "0.01")
        self.assertEqual(out.returncode, 0)
        self.assertIn("overdue: APP-2", out.stdout)

    def test_report_clears_the_expectation(self):
        self.run_cmd("expect", "APP-3", "--hours", "5")
        self.assertIn("expected: APP-3", self.run_cmd("list").stdout)
        self.run_cmd("report", "APP-3", "--status", "done", "--text", "ok")
        self.assertNotIn("expected:", self.run_cmd("list").stdout)

    def test_wait_returns_when_a_report_arrives(self):
        timer = threading.Timer(1.5, self.run_cmd, ("report", "APP-4", "--status", "blocked", "--text", "no access"))
        timer.start()
        out = self.run_cmd("wait", "--interval", "1", "--timeout", "0.01")
        timer.join()
        self.assertEqual(out.returncode, 0)
        self.assertIn("APP-4 [blocked]", out.stdout)

    def test_wait_times_out_quietly(self):
        start = time.time()
        self.assertEqual(self.run_cmd("wait", "--interval", "1", "--timeout", "0.0005").returncode, 3)
        self.assertLess(time.time() - start, 20)

    def test_corrupt_expectation_is_reported(self):
        (self.dir / "expect").mkdir(parents=True)
        (self.dir / "expect" / "APP-5.json").write_text("{", encoding="utf-8")
        out = self.run_cmd("wait", "--timeout", "0.01")
        self.assertIn("overdue: APP-5", out.stdout)
        self.assertIn("unreadable", out.stdout)

    def test_bad_input_is_refused(self):
        self.assertEqual(self.run_cmd("report", "../x", "--status", "done", "--text", "a").returncode, 2)
        self.assertEqual(self.run_cmd("report", "APP-6", "--status", "done", "--text", "  ").returncode, 2)
        self.assertEqual(self.run_cmd("report", "APP-6", "--status", "done", "--file", "missing.md").returncode, 2)
        for value in ("0", "-1", "nan", "x"):
            self.assertEqual(self.run_cmd("expect", "APP-6", "--hours", value).returncode, 2)
        self.assertEqual(self.run_cmd("list").stdout.strip(), "nothing")


if __name__ == "__main__":
    unittest.main()
