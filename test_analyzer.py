import unittest
from analyzer import analyze, normalize


class MatchTests(unittest.TestCase):
    def test_case(self):
        self.assertEqual(normalize("  PYTHON,   SQL!"), "python sql")

    def test_partial(self):
        self.assertEqual(analyze("Python SQL Excel", "Python SQL")["score"], 66.7)

    def test_boundaries(self):
        self.assertEqual(analyze("Java SQL Git", "JavaScript SQLite GitHub")["score"], 0)

    def test_aliases(self):
        self.assertEqual(analyze("ML, Power BI, scikit-learn", "machine learning PowerBI sklearn")["score"], 100)

    def test_repetition(self):
        self.assertEqual(analyze("SQL SQL Python", "SQL SQL SQL")["score"], 50)

    def test_empty(self):
        for pair in [(" ", "SQL"), ("Python", "")]:
            with self.assertRaises(ValueError):
                analyze(*pair)

    def test_unknown(self):
        self.assertIsNone(analyze("Kubernetes", "Python")["score"])

    def test_custom(self):
        self.assertEqual(analyze("Kubernetes, ML", "Kubernetes", "Kubernetes,ml")["missing"], ["Machine Learning"])

    def test_symbols(self):
        self.assertEqual(analyze("C++ and C#", "C++")["missing"], ["C#"])

    def test_evidence(self):
        result = analyze("SQL", "Python\nUsed SQL.\nSQL again.")
        self.assertEqual(result["other"], ["Python"])
        self.assertEqual(result["resume"]["SQL"], "Used SQL.")

    def test_text_only(self):
        self.assertEqual(analyze("SQL", "No SQL experience")["score"], 100)
