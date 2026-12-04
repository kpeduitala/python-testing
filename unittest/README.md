# Yksikkötestaus Pythonin unittestillä

Harjoittele ensin yhden testin ajamista. Etene sitten tavallisista syötteistä virhetilanteisiin, toistuviin testitapauksiin, testien valmisteluun ja riippuvuuden korvaamiseen.

Aja koko kokonaisuus repositorion juuresta.

```sh
python -m unittest discover -s unittest -v
```

Kun olet `unittest`-kansiossa, voit ajaa yhden osion esimerkiksi komennolla `python -m unittest -v test_scripts` tai kaikki osiot komennolla `python -m unittest discover -v`. Löytökomento etsii oletuksena tiedostot, joiden nimi vastaa mallia `test*.py`. Testimetodin nimen pitää alkaa etuliitteellä `test`. Tässä materiaalissa käytetään selkeyden vuoksi muotoja `test_*.py` ja `test_...`.

## 1. Ensimmäinen testi

Avaa [test_hello_world.py](test_hello_world.py) ja [hello_world.py](hello_world.py). Testiluokka perii `unittest.TestCase`-luokan. Testi kutsuu funktiota ja vertaa palautusarvoa odotettuun merkkijonoon.

Aja `unittest`-kansiossa `python -m unittest -v test_hello_world`. Muuta testin odotettua merkkijonoa hetkeksi, aja testi uudelleen ja etsi tulosteesta `FAIL` ja `AssertionError`. Palauta sitten alkuperäinen odotusarvo.

## 2. Tavalliset syötteet ja raja-arvot

Tutki [test_scripts.py](test_scripts.py) ja [scripts.py](scripts.py). Valmistele ensin syöte, kutsu testattavaa funktiota ja tarkista tulos. Kutsu `assertEqual(todellinen, odotettu)` näyttää epäonnistuessaan vertailun molemmat arvot. Käytä totuusarvoille tarvittaessa `assertTrue`- tai `assertFalse`-tarkistusta.

Yhteenlaskuesimerkissä `add(6, 7)` palauttaa arvon `13`. Kirjoita oma testi vähennys- tai kertolaskulle ja sisällytä siihen esimerkiksi luku `0`.

Tiedoston `unittest.main(verbosity=2)` vaikuttaa, kun ajat tiedoston suoraan. Komennolla `python -m unittest` tulostuksen tarkkuus valitaan `-v`-valitsimella. Yksityiskohtaisessa tulosteessa näkyy testin docstring-kuvaus, jos sellainen on määritelty.

## 3. Odotetut poikkeukset

Tutki [test_exceptions.py](test_exceptions.py). Tarvittaessa virheellinen syöte kuuluu funktion määriteltyyn toimintaan. `with self.assertRaises(ValueError):` tarkistaa, että lohkon sisällä syntyy odotetun tyyppinen poikkeus.

Kirjoita testi tapaukselle, jossa myös jaettava on nolla. Tarkista ensin poikkeuksen tyyppi. Kokeile seuraavaksi `assertRaisesRegex`-tarkistusta, jos haluat varmistaa myös osan virheilmoituksesta.

## 4. Alitestit

Tutki [test_subtests.py](test_subtests.py). Kun sama sääntö tarkistetaan usealla syötteellä, käytä silmukassa `with self.subTest(...):`. Epäonnistuneen alitestin tuloste kertoo, millä syötteellä virhe havaittiin. Yksi testimetodi lasketaan yhdeksi testiksi, vaikka se suorittaisi useita alitestejä.

Lisää parillisuustestiin uusi negatiivinen parillinen luku ja tarkista, että se läpäisee testin.

## 5. Testin valmistelu ja siivous

Tutki [test_fixtures.py](test_fixtures.py) ja [number_file.py](number_file.py). `setUp` suoritetaan ennen jokaista testimetodia. `TemporaryDirectory` antaa jokaiselle testille oman hakemiston. Rekisteröity `addCleanup` siivoaa hakemiston myös testin epäonnistuessa. `tearDown` on vaihtoehto testin jälkeen tehtäville toimille, kun `setUp` on onnistunut.

Lisää testi tiedostolle, jonka ensimmäinen rivi on tyhjä ja toisella rivillä on kokonaisluku. Tarkista tulos.

## 6. Riippuvuuden korvaaminen mockilla

Tutki [test_mock.py](test_mock.py). Testaa lukujen käsittelyä korvaamalla hetkeksi `Path.read_text` siinä moduulissa, jossa sitä kutsutaan. `patch` palauttaa alkuperäisen toteutuksen lohkosta poistuttaessa. Mockilla voit määrittää palautusarvon tai poikkeuksen ja tarkistaa, millä argumenteilla riippuvuutta kutsuttiin.

Muuta mockin palauttamaa tekstiä ja lisää odotettuun listaan sitä vastaava luku. Vertaa tämän testin valmistelua osion 5 oikeaa tiedostoa käyttävään testiin.

## Tulosten tulkinta

- `OK` kertoo, että löydetyt testit onnistuivat. Tarkista myös testien määrä. Tämän materiaalin koko ajon odotettu määrä on **15 testiä**.
- `FAIL` tarkoittaa tyypillisesti, että testin tarkistus epäonnistui.
- `ERROR` tarkoittaa, että testin aikana syntyi odottamaton poikkeus.
- `Ran 0 tests` tarkoittaa, ettei yhtään testiä löydetty. Tarkista työhakemisto, tiedoston nimi ja metodin nimen etuliite.
