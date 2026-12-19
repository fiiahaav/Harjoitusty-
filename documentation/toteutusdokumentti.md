# Toteutusdokumentti
## Ohjelman yleisrakenne
 
Ohjelmassa on toteutettu suomenkielinen kirjoitusvirheiden korjaaja, joka hyödyntää Damerau–Levenshtein-etäisyyttä ja itse toteutettua Trie-tietorakennetta. Ohjelma etsii käyttäjän syöttämälle sanalle lähimmät vaihtoehdot noin 93 000 suomenkielistä sanaa sisältävästä sanakirjasta.
 
Ohjelman toiminnallisuudet on jaettu seuraaviin komponentteihin:
 
**main.py:** Sisältää komentorivikäyttöliittymän. Käyttäjä syöttää tarkistettavan sanan, minkä jälkeen ohjelma tulostaa lähimmät korjausehdotukset ja niiden etäisyydet.
 
**app.py:** Sisältää Flaskilla toteutetun selainkäyttöliittymän. Käyttäjä voi kirjoittaa tarkistettavan sanan ja valita, näytetäänkö 5, 10 vai 15 korjausehdotusta. Ohjelma tunnistaa myös tyhjän syötteen sekä tilanteen, jossa sana löytyy jo sanakirjasta.
 
**levenshtein.py:** Sisältää Damerau–Levenshtein-etäisyysalgoritmin toteutuksen. Algoritmi laskee kahden merkkijonon välisen muokkausetäisyyden dynaamisen ohjelmoinnin avulla. Etäisyyden laskemisessa käytetään kaksiulotteista taulukkoa.
 
**trie.py:** Sisältää itse toteutetun Trie-tietorakenteen. Trie tallentaa sanat kirjain kerrallaan ja hyödyntää sanojen yhteisiä alkuosia. Tietorakenteeseen on toteutettu sanojen lisääminen ja etsiminen sekä `__iter__`-, `__next__`- ja `__str__`-metodit. Sanojen läpikäynti perustuu syvyyshakuun.
 
**dictionary.py:** Vastaa sanakirjan lataamisesta ja korjausehdotusten etsimisestä. Sanakirjan sanat tallennetaan Trie-rakenteeseen. Korjausehdotusten etsimisessä ohjelma laskee Damerau–Levenshtein-etäisyyden käyttäjän syötteen ja sanakirjan sanojen välille. Lähimmät vaihtoehdot valitaan Pythonin `heapq.nsmallest()`-funktion avulla.
 
**index.html ja style.css:** Sisältävät selainkäyttöliittymän HTML-rakenteen ja CSS-muotoilut.


 
## Saavutetut aika- ja tilavaativuudet
 
### Damerau–Levenshtein-etäisyys
 
Algoritmin aikavaativuus on O(mn), missä m ja n ovat vertailtavien sanojen pituudet.
 
Algoritmi muodostaa kaksiulotteisen taulukon, jonka koko on (m+1) × (n+1). Taulukon jokainen solu käsitellään kerran, ja yksittäisen solun laskeminen vaatii vakioajan.
 
Tilavaativuus on O(mn), koska koko taulukko tallennetaan muistiin.
 
Toteutus huomioi kirjaimen lisäämisen, poistamisen, korvaamisen sekä kahden vierekkäisen kirjaimen vaihtamisen. Toteutettu algoritmi vastaa Damerau–Levenshtein-etäisyyden rajoitettua Optimal String Alignment (OSA) -varianttia.


 
### Trie-tietorakenne
 
Yksittäisen sanan lisäämisen aikavaativuus on keskimäärin O(m), missä m on sanan pituus.
 
Myös sanan etsimisen aikavaativuus on keskimäärin O(m), koska sana käydään läpi kirjain kerrallaan.
 
Trien tilavaativuus riippuu tallennettavien erillisten etuliitteiden määrästä. Jos kaikkien sanojen yhteenlaskettu pituus on L, tilavaativuuden yläraja on O(L).
 
Trien iterointi käy kaikki solmut läpi syvyyshaulla. Nykyisessä toteutuksessa sanat kerätään ensin listaan, minkä vuoksi iterointi tarvitsee myös lisämuistia.


 
### Korjausehdotusten etsiminen
 
Korjausehdotusten hakemisessa ohjelma käy läpi kaikki sanakirjan sanat ja laskee jokaiselle Damerau–Levenshtein-etäisyyden.
 
Jos sanakirjassa on k sanaa ja vertailtavien sanojen pituudet ovat m ja n, etäisyyslaskennan kokonaisaikavaativuus on O(kmn).
 
Korjausehdotusten valinnassa käytetään `heapq.nsmallest()`-funktiota. Kun palautettavien ehdotusten määrä on r, valinnan aikavaativuus on O(k log r).
 
Nykyisessä toteutuksessa kaikki ehdokkaat tallennetaan ensin listaan, joten tämä vaihe tarvitsee O(k) lisämuistia.


 
## Suorituskyky- ja O-analyysivertailu
 
Ohjelman käyttämä sanakirja sisältää noin 93 000 sanaa.
 
Alkuperäisessä toteutuksessa sanat tallennettiin Pythonin listaan. Myöhemmin sanakirjan tallentamiseen toteutettiin oma Trie-tietorakenne ohjaajan palautteen perusteella.
 
Trie mahdollistaa yhteisten alkuosien hyödyntämisen sanojen tallentamisessa sekä tehokkaan yksittäisen sanan etsimisen.
 
Nykyisessä korjausehdotusten haussa ohjelma käy kuitenkin edelleen kaikki sanat läpi, joten Trie ei vielä vähennä varsinaisten etäisyysvertailujen määrää.
 
Korjausehdotusten valintaa on parannettu käyttämällä `heapq.nsmallest()`-funktiota koko tuloslistan järjestämisen sijaan.


 
## Työn mahdolliset puutteet ja parannusehdotukset
 
Ohjelman suurin kehityskohde liittyy korjausehdotusten hakemisen suorituskykyyn.
 
Nykyinen toteutus käy kaikki sanakirjan sanat läpi ja laskee etäisyyden jokaiselle sanalle erikseen. Tämä kasvattaa hakuaikaa erityisesti suurilla sanakirjoilla.
 
Mahdollinen jatkokehityskohde olisi toteuttaa Trie-pohjainen etäisyyshaku, jossa yhteisten etuliitteiden laskentatuloksia voitaisiin hyödyntää uudelleen. Tällöin kaikkia sanakirjan sanoja ei tarvitsisi välttämättä vertailla erikseen.
 
Lisäksi ohjelman käyttämä Damerau–Levenshtein-algoritmi toteuttaa rajoitetun OSA-variantin. Täysin rajoittamattoman Damerau–Levenshtein-etäisyyden toteuttaminen voisi olla yksi jatkokehityskohde.
 
Korjausehdotusten järjestämisessä voitaisiin myös hyödyntää sanojen yleisyyttä. Nykyinen toteutus järjestää ehdotukset muokkausetäisyyden perusteella, eikä huomioi sanojen esiintymistiheyttä.


 
## Laajojen kielimallien käyttö
 
Projektin toteuttamisessa on käytetty Microsoft Copilot -tekoälyavustajaa, joka perustuu GPT-kielimalleihin.
 
Tekoälyä on hyödynnetty algoritmien ja tietorakenteiden toimintaperiaatteiden ymmärtämisessä
 
Erityisesti tekoälyä on käytetty Damerau–Levenshtein-algoritmin ja Trie-tietorakenteen toteutuksen ymmärtämiseen. Lisäksi tekoälyltä on pyydetty apua yksikkötestien suunnitteluun, virhetilanteiden ratkaisemiseen sekä Flask-käyttöliittymän kehittämiseen.
 
Tekoälyä on käytetty myös Git-versionhallintaan liittyvien ongelmien selvittämisessä.
 

 
## Lähteet
 
- [Damerau–Levenshtein-etäisyys](https://www.youtube.com/watch?v=mo_10k-L2zY)
- [Youtube-videot algoritmistä](https://www.youtube.com/watch?v=pLpCUchwvbM)
- [Trie-tietorakenne](https://en.wikipedia.org/wiki/Trie)
- [Pythonin dokumentaatio](https://docs.python.org/3/)
- [everyfinnishword, suomenkielinen sanalista](https://github.com/hugovk/everyfinnishword/blob/master/kaikkisanat.txt)
  
 
