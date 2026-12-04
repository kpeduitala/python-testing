import unittest

from hello_world import hello_world


class TestHelloWorld(unittest.TestCase):
    def test_hello_world(self):
        """Funktio palauttaa odotetun tervehdyksen."""
        self.assertEqual(hello_world(), "Hello, World!")


if __name__ == "__main__":
    unittest.main(verbosity=2)
