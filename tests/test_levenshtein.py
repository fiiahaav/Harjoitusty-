import sys
import os

sys.path.append(os.path.abspath("src"))

from levenshtein import laske_etaisyys, laske_seuraava_rivi


def test_samat_sanat():
    assert laske_etaisyys("kissa", "kissa") == 0


def test_poisto():
    assert laske_etaisyys("kissa", "kisa") == 1


def test_lisays():
    assert laske_etaisyys("kisa", "kissa") == 1


def test_korvaus():
    assert laske_etaisyys("kissa", "kissi") == 1

def test_vierekkaisten_merkkien_vaihto():
    assert laske_etaisyys("abc", "acb") == 1

def test_seuraavan_rivin_laskenta():
    edellinen_rivi = [0, 1, 2, 3, 4, 5]

    tulos = laske_seuraava_rivi("kissa", edellinen_rivi, "k")

    assert tulos == [1, 0, 1, 2, 3, 4]

def test_molemmat_sanat_tyhjia():
    assert laske_etaisyys("", "") == 0


def test_ensimmainen_sana_tyhja():
    assert laske_etaisyys("", "kissa") == 5


def test_toinen_sana_tyhja():
    assert laske_etaisyys("koira", "") == 5


def test_yksi_kirjain():
    assert laske_etaisyys("a", "b") == 1


def test_useita_korvauksia():
    assert laske_etaisyys("kissa", "koira") == 3


def test_merkkien_vaihto_alussa():
    assert laske_etaisyys("ab", "ba") == 1

def test_merkkien_vaihto_lopussa():
    assert laske_etaisyys("kissa", "kisas") == 1


def test_suomenkieliset_merkit():
    assert laske_etaisyys("käsi", "kasi") == 1


def test_etaisyys_on_symmetrinen():
    assert laske_etaisyys("kissa", "kisa") == laske_etaisyys("kisa", "kissa")