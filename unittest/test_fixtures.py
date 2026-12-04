import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from number_file import load_numbers


class TestNumberFile(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "luvut.txt"

    def test_load_numbers(self):
        """Luvut luetaan järjestyksessä ja tyhjä rivi ohitetaan."""
        self.path.write_text("4\n\n-2\n0\n", encoding="utf-8")
        self.assertEqual(load_numbers(self.path), [4, -2, 0])

    def test_load_empty_file(self):
        """Tyhjä tiedosto tuottaa tyhjän listan."""
        self.path.write_text("", encoding="utf-8")
        self.assertEqual(load_numbers(self.path), [])

    def test_load_file_with_invalid_line(self):
        """Virheellinen rivi aiheuttaa ValueError-poikkeuksen."""
        self.path.write_text("4\nomena\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            load_numbers(self.path)
