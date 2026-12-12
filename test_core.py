# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_result(self):
        self.assertEqual(run(E)["results"][0]["url"],"https://example.test/docs")
    def test_dedup(self):
        d=copy.deepcopy(E);d["fixture"]["results"]*=2;self.assertEqual(len(run(d)["results"]),1)
    def test_limit(self):
        self.assertRaises(ValueError,run,dict(E,limit=0))
    def test_unsafe_url(self):
        d=copy.deepcopy(E);d["fixture"]["results"][0]["url"]="file:///demo";self.assertEqual(run(d)["results"],[])
    def test_http(self):
        from core import origin;self.assertRaises(ValueError,origin,"http://example.test")
    def test_live_mock(self):
        from core import live
        with patch("core.request",return_value=E["fixture"]) as q:self.assertEqual(live(E,"https://example.test")["source"],"provider");self.assertIn("format=json",q.call_args.args[1])
