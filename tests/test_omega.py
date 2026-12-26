import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import omega

SAMPLE = Path("examples/case.json")


class TestOmega(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "review"
        self.case = omega.load_case(SAMPLE)

    def statuses(self):
        db = sqlite3.connect(self.folder / "run.sqlite3")
        try:
            return dict(db.execute("SELECT role, status FROM steps"))
        finally:
            db.close()

    @patch("omega.HTTPConnection")
    def test_demo_is_local(self, connection):
        report = omega.review(self.case, self.folder)
        self.assertIn("End of run.", report.read_text(encoding="utf-8"))
        self.assertEqual(list(self.statuses().values()), ["PREVIEW"] * 10)
        connection.assert_not_called()

    @patch("omega.review")
    @patch("omega.sys.stdin.isatty", return_value=False)
    def test_no_piped_approval(self, tty, review):
        with self.assertRaises(ValueError):
            omega.main(["run", str(SAMPLE)])
        review.assert_not_called()

    @patch("omega.review")
    @patch("omega.sys.stdin.isatty", return_value=True)
    @patch("builtins.input", return_value="no")
    def test_cancel(self, answer, tty, review):
        self.assertEqual(omega.main(["run", str(SAMPLE)]), 1)
        review.assert_not_called()

    @patch("omega.review")
    @patch("omega.sys.stdin.isatty", return_value=True)
    @patch("builtins.input", return_value="RUN")
    def test_explicit_run(self, answer, tty, review):
        omega.main(["run", str(SAMPLE), "--model", "local"])
        review.assert_called_once()
        self.assertEqual(review.call_args.args[2], "local")

    @patch("omega.HTTPConnection")
    def test_handoff_and_repetition(self, connection):
        response = connection.return_value.getresponse.return_value
        response.status = 200
        response.read.return_value = b'{"done":true,"response":"example finding"}'
        omega.review(self.case, self.folder, "local")
        self.assertEqual(connection.call_count, 10)
        self.assertEqual(self.statuses()["SPECTRE"], "DONE")
        self.assertEqual(self.statuses()["OMEGA"], "DUPLICATE")
        self.assertIn("example finding", connection.return_value.request.call_args.args[2])

    @patch("omega.HTTPConnection")
    def test_stop_on_redirect(self, connection):
        connection.return_value.getresponse.return_value.status = 302
        with self.assertRaises(RuntimeError):
            omega.review(self.case, self.folder, "local")
        self.assertEqual(self.statuses(), {"SPECTRE": "FAILED"})
        connection.assert_called_once_with("127.0.0.1", 11434, timeout=300)

    def test_invalid_input(self):
        self.folder.write_text('{"mission":"", "notes":[]}', encoding="utf-8")
        with self.assertRaises(ValueError):
            omega.load_case(self.folder)

    def test_never_overwrite(self):
        omega.review(self.case, self.folder)
        with self.assertRaises(FileExistsError):
            omega.review(self.case, self.folder)
