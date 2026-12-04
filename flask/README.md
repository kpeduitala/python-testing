# Flask-verkkosovelluksen testaaminen

Testaat tuoterekisterin käyttäjätilin luomista ensin selaimella ja sitten Pythonilla. Lopuksi testaat itsenäisesti yhden tuotetoiminnon. Aikaa kannattaa varata kolme 45 minuutin oppituntia. Pohjatiedoksi riittää, että osaat lukea Python-funktion ja olet nähnyt [yhden unittest-testin](../unittest/).

## Mitä opit?

- Kirjaamaan lähtötilanteen, testidatan sekä odotetun ja havaitun tuloksen.
- Tunnistamaan, milloin selain avaa sivun (`GET`) ja milloin se lähettää lomakkeen (`POST`).
- Käyttämään Flaskin testiasiakasta ja tarkistamaan vastauksesta käyttäjälle näkyvän lopputuloksen.
- Kuvaamaan poikkeaman niin tarkasti, että joku toinen pystyy toistamaan sen.

## Käynnistä harjoitussovellus

Luo ja aktivoi Python 3.11:n tai uudemman virtuaaliympäristö [kurssin asennusohjeen](../README.md#aloita-yksikkötesteistä) mukaan. Jos tarvitset vain Flask-osion riippuvuudet, asenna ne aktiiviseen virtuaaliympäristöön komennolla `python -m pip install Flask python-dotenv`.

Siirry repositorion juuresta Flask-kansioon ja luo paikallinen SQLite-tietokanta.

```sh
cd flask
python db_setup.py
python -c "import secrets; print(secrets.token_hex(32))"
```

Luo `flask/`-kansioon tiedosto nimeltä `.env`. Lisää rivi `SECRET_KEY=oma_avain` ja korvaa `oma_avain` edellisen komennon tulostamalla arvolla. Avain tarvitaan kirjautuneen käyttäjän istuntoa varten.

```sh
python app.py
```

Avaa selaimessa [http://127.0.0.1:5000/](http://127.0.0.1:5000/). Käytä keksittyjä tunnuksia ja salasanoja. Käyttäjät ja tuotteet tallentuvat tiedostoon `flask/database.db`, joten valitse seuraavalla testikierroksella uusi tunnus, jos tarvitset käyttämättömän tunnuksen. Pysäytä sovellus tarvittaessa painamalla komentorivillä Ctrl+C.

## 1. Testaa rekisteröityminen selaimella

Kopioi [testitapauspohja](testitapauspohja.txt) jokaista tapausta varten. Kirjaa odotettu tulos ennen suoritusta. Täytä havaittu tulos ja tila sen jälkeen.

| Tunnus | Mitä teet | Mitä pitäisi tapahtua |
| --- | --- | --- |
| FL-01 | Rekisteröidy vapaalla tunnuksella ja kirjaudu samoilla tiedoilla. | Rekisteröinti ohjaa kirjautumissivulle. Kirjautumisen jälkeen etusivu avautuu ja valikossa näkyy **Kirjaudu ulos**. |
| FL-02 | Kirjaudu ulos, avaa rekisteröintilomake, jätä käyttäjätunnus tyhjäksi ja lähetä lomake. | Selain pysäyttää lähetyksen ja osoittaa, mikä kenttä puuttuu. |
| FL-03 | Käytä FL-01:ssä luotua tunnusta. Yritä rekisteröidä se uudelleen eri salasanalla ja kirjaudu sitten alkuperäisellä salasanalla. | Rekisteröintisivu kertoo, että tunnus on jo käytössä. Kirjautuminen alkuperäisellä salasanalla onnistuu edelleen. |

Kun kirjaat havaintoa, nimeä näkemäsi sivu, ilmoitus tai virhe. Jos sovellus ei käynnisty, merkitse tila *Estynyt* ja kirjaa syy. Jos sovellus toimii odotuksesta poikkeavalla tavalla, merkitse *Hylätty*. Havaittu sovellusvirhe on kelvollinen testitulos.

## 2. Aja sama testi Pythonilla

Aja seuraava komento `flask/`-kansiossa. Voit avata toisen päätteen tai pysäyttää selainharjoituksessa käynnistämäsi sovelluksen.

```sh
python -m unittest -v test_rekisterointi
```

Avaa [test_rekisterointi.py](test_rekisterointi.py). Siinä on FL-01:n malliratkaisu. `setUp()` tekee jokaiselle testille tyhjän tietokannan, väliaikaisen istuntoavaimen ja Flaskin testiasiakkaan. Testiasiakas lähettää pyynnöt suoraan sovellukselle. Testit voi ajaa ilman selainta, käynnissä olevaa palvelinta tai omaa `.env`-tiedostoa. Selainharjoituksen tiedot säilyvät erillisessä tietokannassa.

| Testin vaihe | Miten sen tunnistaa koodista |
| --- | --- |
| Avaa rekisteröintisivu. | `asiakas.get("/signup")` lähettää GET-pyynnön. Testi tarkistaa koodin 200 ja sivun otsikon. |
| Lähetä rekisteröintilomake. | `asiakas.post("/signup", data=tiedot)` lähettää POST-pyynnön. Koodi 302 kertoo uudelleenohjauksesta, jonka kohde näkyy `Location`-otsakkeessa. |
| Kirjaudu uudella tunnuksella. | Testiasiakas seuraa kirjautumisen uudelleenohjausta. Testi tarkistaa, että etusivu avautuu ja uloskirjautumislinkki näkyy. |

Muuta hetkeksi ensimmäinen odotettu tilakoodi 200 arvoksi 404 ja aja testi. Katso tulosteesta, mikä tarkistus epäonnistui ja mikä arvo saatiin. Palauta 200 ja tarkista, että testi läpäisee uudelleen.

## 3. Automatisoi virhetilanne ja testaa tuoteominaisuus

1. Lisää mallin rinnalle yksi oma `test_`-alkuinen metodi. Valitse FL-02 tai FL-03.
   - **FL-02.** Lähetä POST-pyyntö, jossa käyttäjätunnus on tyhjä. Testiasiakas ohittaa selaimen lomaketarkistuksen, joten harjoittelet tässä Flaskin omaa tarkistusta. Odota tilakoodia 400 ja ilmoitusta **Anna käyttäjätunnus ja salasana.** Tarkista, että testitietokannan käyttäjämäärä pysyy nollassa. Voit lukea määrän avaamalla tietokannan `get_db_connection()`-funktiolla ja suorittamalla kyselyn `SELECT COUNT(*) FROM users`.
   - **FL-03.** Luo omaan testitietokantaan ensin yksi käyttäjä onnistuneella POST-pyynnöllä. Yritä luoda sama tunnus eri salasanalla. Odota tilakoodia 409 ja ilmoitusta **Käyttäjätunnus on jo käytössä.** Tarkista kirjautumalla, että alkuperäinen salasana toimii edelleen.
2. Valitse selaimessa yksi tuotetoiminto. Voit esimerkiksi lisätä tuotteen, muokata sen määrää ja tarkistaa, että uusi määrä näkyy etusivun tuotelistalla. Kirjaa vaiheisiin testidata, kuten tuotteen nimi ja määrät ennen muutosta ja sen jälkeen.
3. Aja testit uudelleen. Palauta muokkaamasi `test_rekisterointi.py` ja neljä täytettyä testitapausta eli FL-01–FL-03 sekä tuotetapaus. Testitapaukset voi liittää tekstinä itslearningiin, Teamsiin tai GitHubiin tai palauttaa yhtenä `.txt`-tiedostona opettajan käyttämään kanavaan.

Työ on valmis, kun toinen opiskelija pystyy toistamaan kirjauksesi, automaattiset testit voi ajaa samalla komennolla ja osaat osoittaa koodista, mitä oma testi tarkistaa.

## Opettajalle

Ensimmäisellä oppitunnilla täyttäkää FL-01 yhdessä ennen testaamista. Toisella muuttakaa yhdessä odotettua tilakoodia ja verratkaa epäonnistuneen ja läpäisseen ajon tulosteita. Kolmannella tarkista opiskelijan omasta testistä, että se valmistelee tarvitsemansa lähtötilanteen itse. Palautetta antaessa kiinnitä huomiota siihen, onko havaittu tulos kuvattu riittävän tarkasti ja tarkistaako automaattinen testi käyttäjälle näkyvän lopputuloksen.

[Flaskin virallinen testausohje](https://flask.palletsprojects.com/en/stable/testing/)
