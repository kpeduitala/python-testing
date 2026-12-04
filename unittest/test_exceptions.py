import unittest

from scripts import divide, find_max, find_min


class TestExceptions(unittest.TestCase):
    def test_divide_by_zero(self):
        """Nollalla jakaminen aiheuttaa ValueError-poikkeuksen."""
        with self.assertRaises(ValueError):
            divide(5, 0)

    def test_find_max_of_empty_list(self):
        """Tyhjällä listalla ei ole suurinta arvoa."""
        with self.assertRaises(ValueError):
            find_max([])

    def test_find_min_of_empty_list(self):
        """Tyhjällä listalla ei ole pienintä arvoa."""
        with self.assertRaises(ValueError):
            find_min([])
