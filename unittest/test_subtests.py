import unittest

from scripts import is_even, is_prime


class TestNumberProperties(unittest.TestCase):
    def test_is_even(self):
        """Parillisuutta tarkistetaan positiivisilla ja negatiivisilla luvuilla sekä nollalla."""
        for number, expected in [(2, True), (3, False), (0, True), (-3, False)]:
            with self.subTest(number=number):
                self.assertEqual(is_even(number), expected)

    def test_is_prime(self):
        """Alkuluvun määritelmä pätee myös raja-arvoilla."""
        for number, expected in [(0, False), (1, False), (2, True), (4, False), (7, True)]:
            with self.subTest(number=number):
                self.assertEqual(is_prime(number), expected)
