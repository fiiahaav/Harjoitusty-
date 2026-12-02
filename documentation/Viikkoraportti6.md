# Viikkoraportti 6

Viikon aikana olen keskittynyt projektin viimeistelyyn sekä käyttöliittymän ja dokumentaation kehittämiseen. Olen jatkanut Flaskilla toteutetun selainkäyttöliittymän parantamista ja lisännyt mahdollisuuden valita näytettävien korjausehdotusten määrän. Käyttöliittymässä käyttäjä voi nyt valita, näytetäänkö viisi, kymmenen vai viisitoista lähintä korjausehdotusta.

Olen kehittänyt projektin käytettävyyttä ja käyttöliittymän ulkoasua. Lisäksi olen päivittänyt projektin käynnistysohjeita vastaamaan nykyistä Flask-pohjaista toteutusta.

Projektin koodin laatua on tarkasteltu Pylint-työkalun avulla. Olen korjannut työkalun raportoimia puutteita lisäämällä moduuli- ja funktiodocstringejä sekä siistimällä koodin rakennetta. Näiden muutosten seurauksena projektin Pylint-arvosana nousi yli yhdeksään pisteeseen.

Olen myös jatkanut testauksen kehittämistä. Trie-tietorakenteelle on lisätty rakenteen muodostumista tarkasteleva testi ohjaajalta saadun palautteen pohjalta. Lisäksi olen tarkistanut projektin testikattavuuden coverage-työkalulla. Projektin testikattavuus on tällä hetkellä 99 prosenttia.

Viikon aikana olen aloittanut testausdokumentin kirjoittamisen. Dokumenttiin on koottu tiedot yksikkötesteistä, testausmenetelmistä sekä testikattavuudesta.

## Seuraavaksi tehtävät asiat

Seuraavaksi tarkoituksena on testata käyttöliittymän toimintaa erilaisilla syötteillä. Erityisesti tarkoituksena on tarkistaa tyhjän syötteen käsittely sekä tilanteet, joissa käyttäjän syöttämä sana löytyy jo sanakirjasta.

Lisäksi tarkoituksena on viimeistellä toteutusdokumentti, testausdokumentti sekä käyttöohjeet. 


## Tuntikirjanpito

30.11. Flask-käyttöliittymän kehittäminen ja käyttöliittymän asetusten lisääminen, 2 h.

1.12. Trie-tietorakenteen testien täydentäminen ja rakennetestin kehittäminen, 2 h.

2.12. 
- Pylint-tarkastukset ja koodin laadun parantaminen 2 h
- Testikattavuuden mittaaminen coverage-työkalulla sekä testausdokumentin aloittaminen 2 h 
- README-tiedoston päivittäminen ja projektin dokumentaation viimeistely, 1 h
- Tiedostojen siirtäminen oikeaan paikkaan ja dokumenttien tarkistaminen 0,5 h

Yhteensä: 
5,5 h

