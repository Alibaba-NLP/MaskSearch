import unittest
from unittest.mock import patch

from src.multi_agent import web_news_get


class GoogleResultsTest(unittest.TestCase):
    @patch.object(web_news_get.time, "sleep")
    @patch.object(web_news_get, "GoogleSearch")
    def test_keep_valid_results_around_incomplete_hits(self, search, sleep):
        search.return_value.get_dict.return_value = {
            "organic_results": [
                {"title": "A", "snippet": "first"},
                {"title": "Missing snippet"},
                {"title": "Null snippet", "snippet": None},
                {"title": "B", "snippet": "second"},
            ]
        }
        self.assertEqual(web_news_get.google("test"), ['"A\\nfirst"', '"B\\nsecond"'])
        search.assert_called_once()
        sleep.assert_not_called()
