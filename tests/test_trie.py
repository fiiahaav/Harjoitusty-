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