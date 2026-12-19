"""Sanakirjan käsittely ja korjausehdotusten haku."""

import heapq

from trie import Trie
from levenshtein import laske_etaisyys

def lue_sanakirja():
    """Lukee sanakirjan ja tallentaa sanat Trie-rakenteeseen."""

    trie = Trie()

    with open("data/allwords.txt", "r", encoding="utf-8") as tiedosto:
        for sana in tiedosto:
            sana = sana.strip().lower()

            if sana:
                trie.lisaa_sana(sana)

    return trie

def etsi_parhaat_ehdotukset(syote, sanat, maara=5):
    """
    Palauttaa lähimmät korjausehdotukset.
    
    Käy Trie-tietorakenteen sanat läpi ja laskee jokaiselle
    Damerau-Levenshtein-etäisyyden käyttäjän syötteeseen.
    """
    
    ehdotukset = []

    for sana in sanat:
        etaisyys = laske_etaisyys(syote, sana)
        ehdotukset.append((etaisyys, sana))


    return heapq.nsmallest(maara, ehdotukset)
