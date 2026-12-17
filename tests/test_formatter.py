import unittest
from docutils.formatter import slugify


class TestFormatter(unittest.TestCase):
    def test_slugify_basic_title(self) -> None:
        self.assertEqual(
            slugify("Chapter 1: Getting Started!"),
            "chapter-1-getting-started",
        )