import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.analyzer import analyze_text


class AnalyzerTests(unittest.TestCase):
    def test_basic_statistics(self):
        text = "Questo è un test. Questa è una seconda frase!"
        metrics = analyze_text(text)

        self.assertEqual(metrics["words"], 9)
        self.assertEqual(metrics["sentences"], 2)
        self.assertEqual(metrics["paragraphs"], 1)
        self.assertGreater(metrics["flesch_reading_ease"], 0)
        self.assertIsInstance(metrics["top_repeated_words"], list)


if __name__ == "__main__":
    unittest.main()
