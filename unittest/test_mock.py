import unittest
from pathlib import Path
from unittest.mock import patch

from number_file import load_numbers


class TestNumberFileWithMock(unittest.TestCase):
    def test_load_numbers_from_mock(self):
        """Teksti käsitellään luvuiksi ja lukemisessa käytetään UTF-8-koodausta."""
        path = Path("luvut.txt")

        with patch(
            "number_file.Path.read_text", autospec=True, return_value="3\n -5 \n"
        ) as read_text:
            self.assertEqual(load_numbers(path), [3, -5])
            read_text.assert_called_once_with(path, encoding="utf-8")

    def test_read_error_propagates(self):
        """Lukemisen poikkeus välittyy kutsujalle."""
        path = Path("luvut.txt")

        with patch(
            "number_file.Path.read_text", autospec=True, side_effect=OSError("lukuvirhe")
        ):
            with self.assertRaises(OSError):
                load_numbers(path)
