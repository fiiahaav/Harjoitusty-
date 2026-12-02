# Viikkoraportti 5

Viikon aikana olen jatkanut kirjoitusvirheiden korjaajan kehittämistä. Olen toteuttanut projektiin oman Trie-tietorakenteen, johon voidaan tallentaa sanoja kirjain kerrallaan. Trie sisältää tällä hetkellä sanojen lisäämiseen ja etsimiseen tarvittavat metodit.

Olen lisäksi toteuttanut Trie-tietorakenteeseen `__iter__`- ja `__next__`-metodit, joiden avulla sen sisältämiä sanoja voidaan käydä läpi tavallisella `for`-silmukalla. Sanojen läpikäynti perustuu syvyyshakuun (DFS). Tämä toteutus perustuu ohjaajalta saamaani palautteeseen.

Olen yhdistänyt Trien suomenkieliseen sanakirja-aineistoon, joka sisältää noin 93 000 sanaa. Olen testannut, että sanakirjan sanat latautuvat Trie-rakenteeseen ja että niitä voidaan käydä läpi iteroinnin avulla.

Olen myös laajentanut projektin yksikkötestausta. Damerau-Levenshtein-algoritmin testien lisäksi olen aloittanut Trie-tietorakenteen testaamisen. Testit kattavat esimerkiksi sanojen lisäämisen, etsimisen ja iteroinnin.

Projektin riippuvuuksien hallintaa on jatkettu Poetrylla, ja olen päivittänyt projektin dokumentaatiota sekä README-tiedostoa.

## Seuraavaksi tehtävät asiat

Seuraavaksi tarkoituksena on yhdistää Trie-tietorakenne kokonaan kirjoitusvirheiden korjausehdotusten hakemiseen ja tarkastella hakualgoritmin suorituskykyä. Lisäksi tarkoituksena on kehittää projektille selainpohjainen käyttöliittymä Flaskilla.

Yksikkötestausta tullaan laajentamaan kattamaan myös sanakirjan lataaminen ja korjausehdotusten etsiminen. Lisäksi aloitan toteutus- ja testausdokumenttien kirjoittamisen.

## Tuntikirjanpito

23.11. Trie-tietorakenteen suunnittelu ja perustoimintojen toteuttaminen, 2 h.

24.11. Sanojen lisäämisen ja etsimisen toteuttaminen sekä testaaminen, 2 h.

25.11. Trien iteroinnin toteuttaminen `__iter__`- ja `__next__`-metodeilla sekä syvyyshaun lisääminen, 3 h.

27.11. Trien yhdistäminen sanakirja-aineistoon ja toiminnallisuuden testaaminen, 2 h.
28.11. Yksikkötestien laajentaminen ja projektin dokumentaation päivittäminen, 2 h.

Yhteensä: 11 h
