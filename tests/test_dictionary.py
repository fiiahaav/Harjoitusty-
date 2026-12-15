"""Sanakirjahaun yksikkötestit."""

import sys
import os

sys.path.append(os.path.abspath("src"))

from trie import Trie
from dictionary import etsi_parhaat_ehdotukset


def luo_testisanakirja():
    """Luo pienen Trie-rakenteen testaamista varten."""
    trie = Trie()

    sanat = [
        "kissa",
        "koira",
        "kisa",
        "koti",
        "kirja",
        "kala"
    ]

    for sana in sanat:
        trie.lisaa_sana(sana)

    return trie


def test_lahin_sana():
    trie = luo_testisanakirja()

    ehdotukset = etsi_parhaat_ehdotukset("kissa", trie)

    assert ehdotukset[0] == (0, "kissa")


def test_kirjoitusvirheen_korjaus():
    trie = luo_testisanakirja()

    ehdotukset = etsi_parhaat_ehdotukset("kisaa", trie)

    assert ehdotukset[0] == (1, "kisa")


def test_ehdotusten_maara():
    trie = luo_testisanakirja()

    ehdotukset = etsi_parhaat_ehdotukset("kissa", trie, maara=3)

    assert len(ehdotukset) == 3


def test_ehdotukset_jarjestyksessa():
    trie = luo_testisanakirja()

    ehdotukset = etsi_parhaat_ehdotukset("kissa", trie)

    etaisyydet = [etaisyys for etaisyys, sana in ehdotukset]

    assert etaisyydet == sorted(etaisyydet)


def test_tyhja_sanakirja():
    trie = Trie()

    ehdotukset = etsi_parhaat_ehdotukset("kissa", trie)

    assert ehdotukset == []