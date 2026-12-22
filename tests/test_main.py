"""Komentorivikäyttöliittymän testit."""

import os
import sys
from unittest.mock import patch

sys.path.append(os.path.abspath("src"))

from main import main


def test_main_vastaanottaa_syotteen():
    """Tarkistaa, että käyttäjän syöte välitetään hakufunktiolle."""

    with patch("main.lue_sanakirja") as mock_sanakirja:
        with patch("main.etsi_parhaat_ehdotukset") as mock_haku:
            with patch("builtins.input", return_value="kisa"):
                main()

    mock_haku.assert_called_once_with(
        "kisa",
        mock_sanakirja.return_value
    )


def test_main_tulostaa_ehdotukset(capsys):
    """Tarkistaa, että ehdotukset ja etäisyydet tulostetaan."""

    with patch("main.lue_sanakirja"):
        with patch(
            "main.etsi_parhaat_ehdotukset",
            return_value=[(1, "kissa"), (2, "kisa")]
        ):
            with patch("builtins.input", return_value="kisaa"):
                main()

    tuloste = capsys.readouterr().out

    assert "Tarkoititko:" in tuloste
    assert "kissa (etäisyys: 1)" in tuloste
    assert "kisa (etäisyys: 2)" in tuloste


def test_main_ei_ehdotuksia(capsys):
    """Tarkistaa tilanteen, jossa ehdotuksia ei löydy."""

    with patch("main.lue_sanakirja"):
        with patch("main.etsi_parhaat_ehdotukset", return_value=[]):
            with patch("builtins.input", return_value="xyz"):
                main()

    tuloste = capsys.readouterr().out

    assert "Tarkoititko:" in tuloste
    assert "etäisyys:" not in tuloste