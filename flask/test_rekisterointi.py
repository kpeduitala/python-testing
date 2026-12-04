from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from app import app
from db_setup import setup_database


class RekisteroinninTestit(unittest.TestCase):
    def setUp(self):
        # Jokainen testi saa oman tyhjän tietokannan ja uuden testiasiakkaan.
        kansio = self.enterContext(TemporaryDirectory())
        tietokanta = Path(kansio) / "testi.db"
        setup_database(tietokanta)
        self.enterContext(patch.dict(app.config, {
            "DATABASE": tietokanta,
            "SECRET_KEY": "vain-automaattisiin-testeihin",
            "TESTING": True,
        }))
        self.asiakas = app.test_client()

    def test_onnistunut_rekisteroityminen(self):
        """FL-01: Uudella tunnuksella voi kirjautua sisään."""
        lomake = self.asiakas.get("/signup")
        self.assertEqual(lomake.status_code, 200)
        self.assertIn("<h2>Rekisteröidy</h2>", lomake.get_data(as_text=True))

        tiedot = {"username": "testi01", "password": "Harjoitussalasana01!"}
        rekisterointi = self.asiakas.post("/signup", data=tiedot)
        self.assertEqual(rekisterointi.status_code, 302)
        self.assertEqual(rekisterointi.headers.get("Location"), "/login")

        kirjautuminen = self.asiakas.post("/login", data=tiedot, follow_redirects=True)
        self.assertEqual(kirjautuminen.status_code, 200)
        self.assertEqual(kirjautuminen.request.path, "/")
        self.assertIn("Kirjaudu ulos", kirjautuminen.get_data(as_text=True))
