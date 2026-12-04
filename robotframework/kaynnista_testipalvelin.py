"""Käynnistä kurssin Flask-sovellus selaintestejä varten."""

import argparse
from pathlib import Path
import secrets
import sys
from tempfile import TemporaryDirectory

from werkzeug.serving import make_server


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portti", type=int, default=5000)
    args = parser.parse_args()

    # flask/ on kurssin sovelluskansio ja app.py tuo db_setup.py:n samasta kansiosta.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "flask"))
    from app import app
    from db_setup import setup_database

    with TemporaryDirectory(prefix="tuoterekisteri-robot-") as kansio:
        tietokanta = Path(kansio) / "robot.db"
        setup_database(tietokanta)
        app.config.update(DATABASE=tietokanta, SECRET_KEY=secrets.token_hex(32))

        with make_server("127.0.0.1", args.portti, app) as palvelin:
            print(f"Testipalvelin: http://127.0.0.1:{palvelin.server_port}/", flush=True)
            print("Pysäytä palvelin painamalla Ctrl+C.", flush=True)
            palvelin.serve_forever()


if __name__ == "__main__":
    main()
