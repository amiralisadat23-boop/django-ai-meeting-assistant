from django.test import SimpleTestCase
from .services import summarize_transcript

class SummaryServiceTests(SimpleTestCase):
    def test_empty_transcript(self):
        self.assertEqual(summarize_transcript(""), "")
    def test_selects_first_sentences(self):
        result = summarize_transcript("First point. Second point. Third point.", max_sentences=2)
        self.assertEqual(result, "First point. Second point.")
