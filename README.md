# Python-ohjelmistotestaus

Kurssilla harjoitellaan Python-koodin yksikkötestausta ja verkkosovelluksen hyväksymistestausta.

| Materiaali | Mitä harjoitellaan |
| --- | --- |
| [Yksikkötestaus unittestillä](unittest/) | Testien kirjoittaminen, ajaminen ja tulosten tulkinta kuuden esimerkin avulla |
| [Flask-verkkosovelluksen testaaminen](flask/) | Testitapausten kirjaaminen, selaintestaus ja testien automatisointi Flaskin testiasiakkaalla |
| [Robot Framework](robotframework/) | Flask-sovelluksen hyväksymistestit selaimella ja testiraportin tulkinta |

## Millä tasolla testataan?

- **Yksikkötesti** tarkistaa yhden toiminnon, esimerkiksi kahden luvun yhteenlaskun.
- **Integraatiotesti** tarkistaa, toimivatko osat yhdessä, esimerkiksi tallentaako sovellus lomakkeella annetun tuotteen tietokantaan.
- **Hyväksymistesti** tarkistaa käyttäjän näkökulmasta, täyttyykö sovittu vaatimus. Esimerkiksi lisätyn tuotteen pitää näkyä tuotelistalla.

## Aloita yksikkötesteistä

Asenna Python ja avaa komentorivi. Aja seuraavat komennot. Jos järjestelmäsi komento on `python3`, käytä sitä `python`-komennon tilalla.

```sh
git clone https://github.com/kpeduitala/python-testing.git
cd python-testing
python -m unittest discover -s unittest -v
```

Yksikkötestit käyttävät Pythonin vakiokirjastoa. Flask- ja Robot Framework -harjoitusten riippuvuuksille kannattaa tehdä oma virtuaaliympäristö. Suorita ensin repositorion juuressa `python -m venv .venv` ja aktivoi ympäristö käyttöjärjestelmäsi komennolla.

| Ympäristö | Aktivointi |
| --- | --- |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| macOS ja Linux | `source .venv/bin/activate` |

Asenna Flask-harjoituksen riippuvuudet komennolla `python -m pip install -r requirements.txt`. Robot Framework -osion asennus sisältää myös selaintestauksen kirjaston ja selaimen. Noudata [osion omaa asennusohjetta](robotframework/#1-asenna-työkalut).

## Dokumentaatio ja lisenssi

- [Pythonin unittest-dokumentaatio](https://docs.python.org/3/library/unittest.html)
- [Flaskin dokumentaatio](https://flask.palletsprojects.com/)
- [Robot Frameworkin dokumentaatio](https://robotframework.org/)
- [MIT-lisenssi](LICENSE)
