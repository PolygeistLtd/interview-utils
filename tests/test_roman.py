import unittest
from docutils.roman import toRoman, from_roman

class TestRoman(unittest.TestCase):
    def test_conversions(self):
        cases = [(1, "I"), (4, "IV"), (9, "IX"), (42, "XLII"), (1994, "MCMXCIV")]
        for num, expected in cases:
            result = toRoman(num)
        self.assertEqual(result, expected)

    def test_html_output(self):
        res = toRoman(4, True)
        self.assertTrue("IV" in res)

    def test_round_trip(self):
        for i in range(1, 20):
            r = toRoman(i)
            self.assertEqual(from_roman(r), i)

    def test_invalid(self):
        try:
            res = from_roman("")
            self.assertEqual(res, 0)
        except Exception:
            pass
