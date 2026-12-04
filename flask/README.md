# Flask-harjoitussovellus

Sovellus on paikallinen testauksen kohde. Sillä voi luoda käyttäjätunnuksen, kirjautua sisään ja ulos sekä lisätä, muokata ja poistaa tuotteita. Sovellus käyttää SQLite-tietokantaa.

## Käynnistä paikallisesti

1. Luo virtuaaliympäristö ja asenna riippuvuudet [repositoriossa annettujen ohjeiden](../README.md) mukaan.
2. Luo `flask/`-kansioon `.env`-tiedosto. Voit luoda harjoituskäyttöön satunnaisen avaimen komennolla `python -c "import secrets; print(secrets.token_hex(32))"`. Kirjoita tulostunut arvo tiedostoon riville `SECRET_KEY=oma_avain` kohdan `oma_avain` tilalle.
3. Suorita repositorion juuresta:

   ```sh
   cd flask
   python db_setup.py
   python app.py
   ```

4. Avaa selaimessa [http://127.0.0.1:5000/](http://127.0.0.1:5000/). Pysäytä sovellus komentorivillä näppäinyhdistelmällä Ctrl+C.

Tietokanta luodaan `flask/database.db`-tiedostoon. Käytä testidataa ja omaa harjoitustunnusta.

## Harjoitus

Kirjaudu sisään ja lisää tuote. Tarkista, että nimi, määrä ja hinta näkyvät tuotelistalla. Muuta määrää, tarkista tallennettu arvo ja poista tuote. Kirjaa jokaiselle vaiheelle odotettu ja havaittu tulos. Käytä lopuksi uloskirjautumista osana käyttäjäpolkua.
