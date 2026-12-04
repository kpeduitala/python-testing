# Selaintestaus Robot Frameworkilla

Testaat kurssin [Flask-tuoterekisteriä](../flask/) Chromium-selaimella. Ensin tarkistat, että tuotelista näkyy. Sen jälkeen automatisoit käyttäjän rekisteröitymisen ja kirjautumisen sekä kokeilet, mitä tapahtuu, kun sama tunnus rekisteröidään uudelleen.

Robot Framework suorittaa testitiedoston vaiheet järjestyksessä. Kukin vaihe kutsuu **avainsanaa**, joka tekee toiminnon tai tarkistaa tuloksen. Browser-kirjasto ohjaa selainta Playwrightin avulla. [Flask-osion Python-testit](../flask/#2-aja-sama-testi-pythonilla) lähettävät pyynnöt suoraan sovellukselle. Tässä harjoituksessa selain täyttää ja lähettää lomakkeen kuten käyttäjä.

## 1. Asenna työkalut

Tarvitset Python 3.11:n tai uudemman. Suorita komennot repositorion juuressa eli `python-testing/`-kansiossa. Jos Python käynnistyy koneellasi komennolla `python3`, käytä sitä virtuaaliympäristön luomiseen.

```sh
python -m venv .venv
```

| Käyttöjärjestelmä | Virtuaaliympäristön aktivointi |
| --- | --- |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| macOS ja Linux | `source .venv/bin/activate` |

```sh
python -m pip install -r robotframework/requirements.txt
rfbrowser install chromium
```

Ensimmäinen komento asentaa Flaskin, Robot Frameworkin ja Browser-kirjaston. Toinen lataa testien käyttämän Chromiumin. Asennus tarvitsee verkkoyhteyden. Node.js tulee Browser-kirjaston asennuksen mukana.

## 2. Käynnistä Flask ja aja ensimmäinen testi

Aja samassa päätteessä seuraava komento ja jätä pääte auki.

```sh
python robotframework/kaynnista_testipalvelin.py
```

Avaa selaimessa [http://127.0.0.1:5000/](http://127.0.0.1:5000/) ja tarkista, että näet **Tuotteet**-otsikon. Käynnistin luo tyhjän SQLite-tietokannan sille ajokerralle sekä väliaikaisen istuntoavaimen. Siksi Flask-osion `.env`-tiedostoa ja `db_setup.py`-komentoa ei tarvita tässä harjoituksessa. Pysäytä palvelin lopuksi painamalla Ctrl+C.

Avaa toinen pääte repositorion juureen ja aktivoi siellä sama virtuaaliympäristö. Aja ensin vain tunnisteella `perus` merkitty testi.

```sh
python -m robot --outputdir robotframework/tulokset --include perus robotframework/tests
```

Testi ajaa Chromiumia taustalla. Jos haluat nähdä selaimen, lisää komentoon `--variable HEADLESS:False` ennen testikansion polkua.

## 3. Lue testi ja aja kaikki esimerkit

Avaa [example.robot](tests/example.robot). Ensimmäinen testi näyttää tältä.

```robotframework
Etusivu näyttää tuotelistan
    [Tags]    perus
    Go To    ${PERUSOSOITE}/
    Get Text    h2    ==    Tuotteet
    Get Element States    table    *=    visible
```

`Go To` avaa sivun. `Get Text` tarkistaa, että `h2`-otsikon teksti on täsmälleen **Tuotteet**. Viimeinen rivi tarkistaa, että sivun taulukko on näkyvissä. `h2` ja `table` ovat valitsimia, joilla selain löytää HTML-elementit.

- `*** Settings ***` lataa kirjastot ja kertoo, mitä tehdään ennen testejä ja niiden jälkeen.
- `*** Variables ***` sisältää esimerkiksi palvelimen osoitteen. `${PERUSOSOITE}` korvautuu ajossa sen arvolla.
- `*** Test Cases ***` sisältää testitapausten nimet, toiminnot ja tarkistukset.
- `*** Keywords ***` sisältää omat avainsanat. Molemmat rekisteröintitestit käyttävät samaa lomakkeen täyttävää avainsanaa.

Sisennä testin vaiheet neljällä välilyönnillä. Erota avainsana ja sen argumentit vähintään kahdella välilyönnillä. Kirjaston valmiit avainsanat, kuten `Get Text`, kirjoitetaan englanniksi. Testitapausten nimet ja omat avainsanat voi kirjoittaa suomeksi.

```sh
python -m robot --outputdir robotframework/tulokset robotframework/tests
```

| Testi | Odotettu tulos |
| --- | --- |
| Etusivu näyttää tuotelistan | **Tuotteet**-otsikko ja taulukko näkyvät. |
| Uudella tunnuksella voi kirjautua sisään | Rekisteröinti avaa kirjautumissivun. Onnistuneen kirjautumisen jälkeen etusivu avautuu ja **Kirjaudu ulos** näkyy. |
| Käytössä olevan tunnuksen rekisteröinti estetään | Rekisteröintisivu näyttää ilmoituksen **Käyttäjätunnus on jo käytössä.** |

Jokainen testi avaa oman selainistunnon. Rekisteröintitestit luovat omat satunnaiset harjoitustunnuksensa, joten testit voi ajaa yksittäin ja uudelleen samalla testipalvelimella.

## 4. Tulkitse tulos ja kirjoita oma testi

Avaa selaimessa `robotframework/tulokset/report.html` nähdäksesi, mitkä testit läpäisivät. Avaa `log.html`, kun haluat tutkia yksittäisiä avainsanoja ja epäonnistumisen syytä. `output.xml` sisältää samat testitulokset koneellisesti luettavassa muodossa.

1. Muuta ensimmäisen testin odotettu otsikko hetkeksi arvoksi `Varasto`. Aja testi tunnisteella `perus`. Etsi lokista tarkistus, joka epäonnistui, ja kirjaa odotettu ja saatu teksti. Palauta `Tuotteet` ja aja testi uudelleen.
2. Lisää testi, jossa avaat `${PERUSOSOITE}/form` kirjautumattomana. Tarkista, että sovellus ohjaa kirjautumissivulle ja että sivulla näkyy **Kirjaudu**-otsikko.
3. Täytä omasta testistä [kurssin testitapauspohja](../flask/testitapauspohja.txt). Kirjaa lähtötilanne, odotettu tulos ja havaittu tulos. Aja kaikki testit ja palauta muokattu `.robot`-tiedosto sekä täytetty testitapaus.

## Jos ajo ei onnistu

| Mitä näet | Mitä tarkistat |
| --- | --- |
| `No module named robot` tai `rfbrowser`-komentoa ei löydy | Aktivoi virtuaaliympäristö siinä päätteessä, jossa ajat komennon, ja asenna osion riippuvuudet. |
| Chromiumin suoritustiedostoa ei löydy | Aja `rfbrowser install chromium` aktiivisessa virtuaaliympäristössä. Jos Linux ilmoittaa puuttuvista järjestelmäkirjastoista, katso [Browserin asennusohje](https://robotframework-browser.org/docs/start/installation/). |
| Selain ei saa yhteyttä osoitteeseen `127.0.0.1:5000` | Varmista, että testipalvelin on käynnissä ensimmäisessä päätteessä ja osoite avautuu selaimessa. |
| Portti 5000 on varattu | Käynnistä testipalvelin valitsimella `--portti 5001` ja lisää Robot-komentoon `--variable PERUSOSOITE:http://127.0.0.1:5001` ennen testikansion polkua. |

[Robot Frameworkin käyttöopas](https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html) · [Browser-kirjaston avainsanat](https://robotframework-browser.org/keywords/)
