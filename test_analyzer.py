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

class ReviewTests(unittest.TestCase):
    def test_basic(self):
        from analyzer import review
        text = "Skills: Python"
        self.assertEqual(review(text, analyze("Python SQL", text))[2:], (30, 5))

    def test_no_keywords(self):
        from analyzer import review
        text = "Technical Skills: Python"
        self.assertIsNone(review(text, analyze("xyz", text))[2])

    def test_full(self):
        from analyzer import review
        text = "Alex alex@example.com\nSkills: SQL\nEducation\nDegree\nProjects\nBuilt 12 reports"
        self.assertEqual(review(text, analyze("SQL", text))[2:], (60, 40))

    def test_sections(self):
        from analyzer import sections
        self.assertEqual(sections("EDUCATION\nDegree\nWork Experience: Analyst")["Experience"], "Analyst")
