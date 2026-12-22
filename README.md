# Harjoitustyö - Sanatarkastaja

Projektissa toteutetaan suomenkielinen kirjoitusvirheiden korjaaja, joka hyödyntää Damerau-Levenshtein-etäisyyttä löytääkseen käyttäjän kirjoittamalle sanalle lähimmät oikeinkirjoitusvaihtoehdot.



## Dokumentaatio
- [Määrittelydokumentti](documentation/maarittelydokumentti.md)
- [Testausdokumentti](documentation/testausdokumentti.md)
- [Toteutusdokumentti](documentation/toteutusdokumentti.md)
- [Viikko 3](documentation/Viikkoraportti3.md)
- [Viikko 5](documentation/Viikkoraportti5.md)
- [Viikko 6](documentation/Viikkoraportti6.md)
  

  

## Projektin käynnistysohjeet
Kloonaa repositio koneellesi ja siirry projektikansioon omalla koneellasi

Asenna riippuvuudet, projektissa käytetään poetrya 

`poetry install`

Käynnistä Flask-sovellus:

`poetry run python src/app.py`


Kun sovellus käynnistyy, avaa selaimessa osoite:

`http://127.0.0.1:5000`





- Sovelluksessa käyttäjä voi syöttää sanan, valita näytettävien korjausehdotusten määrän ja tarkastella etäisyyksiä damerau-Levenshtein etäisyyden perusteella. 


## Testaus
Projektin yksikkötestit voidaan suorittaa komennolla: 

`poetry run pytest`











