# Testausdokumentti

### Yksikkötestit
Projektissa käytetään pytest-kirjastoa yksikkötestien suorittamiseen.

Damerau-Levenshtein-algoritmille on toteutettu testejä, jotka tarkistavat:

- kahden saman sanan etäisyyden
- kirjaimen lisäämisen
- kirjaimen poistamisen
- kirjaimen korvaamisen
- vierekkäisten kirjainten vaihtamisen

Trie-tietorakenteelle on toteutettu testejä, jotka tarkistavat:

- sanojen lisäämisen
- sanojen etsimisen
- Trien iteroinnin
- Trien rakenteen muodostumisen

### Testikattavuus

Testikattavuus mitattu coverage-kirjastolla

Kattavuusraportti luotu komennoilla:

```bash
poetry run coverage run -m pytest
poetry run coverage report -m
```

Tulokset:

<img width="1165" height="438" alt="image" src="https://github.com/user-attachments/assets/9359f75e-0b93-4320-9cfe-ab8f58b2a4f8" />



