import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
import nexus as n


class TestNexus(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = n.DB
        self.addCleanup(setattr, n, "DB", old)
        n.DB = Path(tmp.name) / "test.sqlite3"
        self.data = dict(mission="Atelier", notes="Fictif", model=n.MODELS[0], confirm="LANCER")
        n.init()

    @patch("nexus.local")
    def test_idle(self, local):
        self.assertFalse(n.dispatch("/state", {})["busy"])
        local.assert_not_called()

    @patch("nexus.local")
    def test_cancel(self, local):
        with self.assertRaises(ValueError):
            n.run(dict(self.data, confirm="NON"))
        self.assertFalse(n.history())
        local.assert_not_called()

    @patch("nexus.local", return_value={"done": True, "response": "avis fictif"})
    def test_memory(self, local):
        r = n.run(self.data)
        self.assertEqual(len(r["answers"]), 10)
        self.assertIn("avis fictif", local.call_args.args[2]["prompt"])
        n.init()
        self.assertEqual(n.detail(r["id"]), r)
        self.assertEqual(local.call_count, 10)

    def test_stop(self):
        def stop(*args):
            n.CANCEL.set()
            return "Premier avis"
        with patch("nexus.ask", side_effect=stop):
            result = n.run(self.data)
        self.assertEqual(result["status"], "Arrêtée")
        self.assertEqual(len(result["answers"]), 1)

    @patch("nexus.local", side_effect=ConnectionError)
    def test_no_retry(self, local):
        with self.assertRaises(ConnectionError):
            n.run(self.data)
        self.assertEqual(local.call_count, 1)
        self.assertEqual(n.history()[0]["status"], "Échec")
        self.assertFalse(n.STATE["busy"])

    def test_busy(self):
        with n.LOCK, self.assertRaises(ValueError):
            n.run(self.data)

    def test_link_filter(self):
        for url in ["file:///etc", "https://127.0.0.1/", "https://user:pw@example.org"]:
            with self.assertRaises(ValueError):
                n.verify(url)

    @patch("nexus.local", return_value={"results": [{"url": "https://example.org"},
                                                    {"url": "https://example.org"},
                                                    {"url": "javascript:alert()"}]})
    def test_search(self, local):
        self.assertEqual(len(n.search("cas fictif")), 1)
        self.assertEqual(local.call_count, 1)


if __name__ == "__main__":
    unittest.main()
