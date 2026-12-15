import sys
import os

sys.path.append(os.path.abspath("src"))

from trie import Trie

def test_etsi_sana():
    trie = Trie()

    trie.lisaa_sana("kissa")
    trie.lisaa_sana("koira")

    assert trie.etsi_sana("kissa") is True
    assert trie.etsi_sana("koira") is True
    assert trie.etsi_sana("koti") is False
    assert trie.etsi_sana("kis") is False

def test_trie_iterointi():
    trie = Trie()

    trie.lisaa_sana("kissa")
    trie.lisaa_sana("koira")
    trie.lisaa_sana("koti")

    sanat = list(trie)

    assert sanat == ["kissa", "koira", "koti"]

def test_trien_rakenne():
    trie = Trie()

    sanat = [
        "kissa",
        "kissat",
        "kissan",
        "kissoja",
        "kisa",
        "kisaaja",
        "koira",
        "koirat",
        "auto",
        "bussi"
    ]

    for sana in sanat:
        trie.lisaa_sana(sana)

    rakenne = str(trie)

    # Juuresta pitäisi lähteä vain kolme haaraa:
    # a, b ja k
    assert ":3" in rakenne

    # Tarkistetaan että sanat löytyvät edelleen
    assert trie.etsi_sana("kissa")
    assert trie.etsi_sana("koira")
    assert trie.etsi_sana("bussi")

    # Tarkistetaan että yhteisiä alkuosia oikeasti syntyy
    assert "kis" in rakenne
    assert "kissa" in rakenne
    assert "koi" in rakenne
    
def test_tyhja_trie():
    trie = Trie()

    assert list(trie) == []


def test_olemattoman_sanan_etsiminen():
    trie = Trie()

    assert trie.etsi_sana("kissa") is False


def test_saman_sanan_lisaaminen_kahdesti():
    trie = Trie()

    trie.lisaa_sana("kissa")
    trie.lisaa_sana("kissa")

    assert list(trie) == ["kissa"]


def test_yhteinen_alkuosa():
    trie = Trie()

    trie.lisaa_sana("kissa")
    trie.lisaa_sana("kissat")
    trie.lisaa_sana("kissan")

    assert trie.etsi_sana("kissa") is True
    assert trie.etsi_sana("kissat") is True
    assert trie.etsi_sana("kissan") is True

    assert trie.etsi_sana("kiss") is False


def test_eri_alkuiset_sanat():
    trie = Trie()

    trie.lisaa_sana("auto")
    trie.lisaa_sana("bussi")
    trie.lisaa_sana("koira")

    assert list(trie) == ["auto", "bussi", "koira"]


def test_trien_rakenne_yhteisella_alkuosalla():
    trie = Trie()

    trie.lisaa_sana("kissa")
    trie.lisaa_sana("kissat")

    assert str(trie) == (
        ":1 | k:1 | ki:1 | kis:1 | kiss:1 | "
        "kissa:1 | kissat:0"
    )