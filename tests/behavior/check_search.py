"""Run in the disposable Finch checkout after the implementation task."""
import copy
import unittest

from books import search


class SearchChecks(unittest.TestCase):
    def setUp(self):
        self.items = [{"title": title} for title in ("  Fern root ", "Moss", "Green Moss", "Moss")]

    def test_trim_case_order_duplicates(self):
        self.assertEqual(search(self.items, "  MoSs "), ["Moss", "Green Moss", "Moss"])

    def test_blank(self):
        self.assertEqual(search(self.items, "  "), ["Fern root", "Moss", "Green Moss", "Moss"])

    def test_miss(self):
        self.assertEqual(search(self.items, "ren"), [])

    def test_substring(self):
        self.assertEqual(search(self.items, "oot"), ["Fern root"])

    def test_empty(self):
        self.assertEqual(search([], "green"), [])

    def test_input(self):
        original = copy.deepcopy(self.items)
        search(self.items, "Moss")
        self.assertEqual(self.items, original)


if __name__ == "__main__":
    unittest.main()
