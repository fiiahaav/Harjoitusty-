# Testausdokumentti

## Yksikkötestit

Projektin testauksessa käytetään pytest-kirjastoa. Testejä on yhteensä 43, ja viimeisimmässä onnistuneessa testiajossa kaikki menivät läpi.

Damerau–Levenshtein-algoritmille on toteutettu testejä, jotka tarkistavat kirjaimen lisäämisen, poistamisen, korvaamisen sekä vierekkäisten kirjainten vaihtamisen. Lisäksi testataan tyhjiä merkkijonoja ja suomenkielisiä erikoismerkkejä.

Esimerkkejä testisyötteistä:

| Syöte 1 | Syöte 2 | Odotettu etäisyys |
|---|---|---|
| kissa | kissa | 0 |
| kissa | kisa | 1 |
| abc | acb | 1 |
| käsi | kasi | 1 |

Trie-tietorakenteelle on toteutettu testejä, jotka tarkistavat sanojen lisäämisen, etsimisen, iteroinnin ja rakenteen muodostumisen. Esimerkiksi sanan `kissa` lisäämisen jälkeen tarkistetaan, että sana löytyy, mutta sen alkuosa `kis` ei löydy kokonaisena sanana.

Sanakirjahaun testeissä tarkistetaan lähimpien korjausehdotusten löytyminen, ehdotusten järjestys ja määrä sekä tyhjän sanakirjan käsittely.

Flask-käyttöliittymän testeissä tarkistetaan etusivun latautuminen, tyhjän syötteen käsittely, oikein kirjoitetun sanan tunnistaminen sekä korjausehdotusten määrän valinta (5, 10 ja 15).

Komentorivikäyttöliittymän (`main.py`) testeissä tarkistetaan käyttäjän syötteen vastaanottaminen, korjausehdotusten tulostaminen etäisyyksineen sekä tilanne, jossa ehdotuksia ei löydy.

## Testien suorittaminen

Projektin riippuvuudet asennetaan komennolla:

```bash
poetry install
```

Testit suoritetaan komennolla:

```bash
poetry run pytest
```

## Testikattavuus

Testikattavuus on mitattu coverage-kirjastolla seuraavilla komennoilla:

```bash
poetry run coverage run --branch --source=src -m pytest
poetry run coverage report -m
```

Viimeisimmässä raportoidussa mittauksessa kokonaiskattavuus oli **97 %**.

<img width="1132" height="428" alt="image" src="https://github.com/user-attachments/assets/ef7856ff-d11a-40cc-b737-38220066aa80" />



