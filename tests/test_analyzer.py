import unittest
from loghunter.analyzer import analyze


class AnalyzeTests(unittest.TestCase):
    def test_summary(self):
        r = analyze(['127.0.0.1 - - [07/Dec/2026:12:00:00 +0000] "GET /api?q=x HTTP/1.1" 503 12',
                     '{"level":"INFO","path":"/api","status":200}', 'broken'])
        self.assertEqual(r['valid'], 2)
        self.assertEqual(r['invalid'], 1)
        self.assertEqual(r['error_rate'], .5)
        self.assertEqual(r['top_paths'], {'/api': 2})

    def test_empty(self):
        self.assertEqual(analyze([])['error_rate'], 0)
