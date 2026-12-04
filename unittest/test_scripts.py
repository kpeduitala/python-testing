import unittest

from scripts import add, divide, find_max, reverse_string


class TestScripts(unittest.TestCase):
    def test_add(self):
        """Kahden positiivisen luvun summa on 13."""
        actual = add(6, 7)
        self.assertEqual(actual, 13)

    def test_divide(self):
        """Jako palauttaa tuloksen myös silloin, kun se ei ole kokonaisluku."""
        self.assertEqual(divide(5, 2), 2.5)

    def test_find_max_with_only_negative_numbers(self):
        """Suurin alkio löytyy myös pelkistä negatiivisista luvuista."""
        self.assertEqual(find_max([-8, -2, -5]), -2)

    def test_reverse_empty_string(self):
        """Tyhjä merkkijono pysyy tyhjänä."""
        self.assertEqual(reverse_string(""), "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
