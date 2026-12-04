# Hyväksymistestaus Robot Frameworkilla

Robot Frameworkin testit kuvataan avainsanoilla, kuten `Open Browser` ja `Title Should Be`. [Esimerkkitesti](tests/example.robot) käyttää SeleniumLibrarya, avaa Googlen Chromella, tarkistaa sivun otsikon ja sulkee selaimen.

## Aja esimerkkitesti

Luo virtuaaliympäristö ja asenna riippuvuudet [repositoriossa annettujen ohjeiden](../README.md) mukaan. Esimerkin ajo edellyttää Chromea, yhteensopivaa ChromeDriveria ja verkkoyhteyttä.

Suorita repositorion juuresta:

```sh
python -m robot robotframework/tests
```

Avaa ajon jälkeen `report.html` nähdäksesi yhteenvedon. Tiedosto `log.html` näyttää testin yksittäiset vaiheet ja `output.xml` sisältää tulokset koneellisesti luettavassa muodossa.

## Lue ja sovella esimerkkiä

- `*** Settings ***` tuo testissä käytettävän kirjaston.
- `*** Test Cases ***` sisältää testitapausten nimet ja vaiheet.
- Avainsanan ja sen argumenttien välissä käytetään vähintään kahta välilyöntiä.

Kirjoita oma testi [paikallisen Flask-sovelluksen](../flask/) etusivulle. Avaa sivu, tarkista yksi käyttäjälle näkyvä tieto ja sulje selain. Kirjaa testitapauksen nimeen, minkä vaatimuksen se tarkistaa.
