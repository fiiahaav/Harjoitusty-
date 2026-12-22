"""Flask-käyttöliittymän testit."""

import sys
import os

sys.path.append(os.path.abspath("src"))

import pytest

import app as flask_app
from trie import Trie


@pytest.fixture
def client(monkeypatch):
    """Luo Flask-testiasiakkaan ja pienen sanakirjan."""

    trie = Trie()

    for sana in ["kissa", "koira", "kisa", "koti", "kirja"]:
        trie.lisaa_sana(sana)

    monkeypatch.setattr(flask_app, "sanat", trie)

    flask_app.app.config["TESTING"] = True

    with flask_app.app.test_client() as test_client:
        yield test_client


def test_etusivu(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Sanatarkastaja" in response.get_data(as_text=True)


def test_tyhja_syote(client):
    response = client.post(
        "/",
        data={"sana": "", "maara": "5"}
    )

    assert response.status_code == 200
    assert "Et kirjoittanut sanaa." in response.get_data(as_text=True)


def test_oikein_kirjoitettu_sana(client):
    response = client.post(
        "/",
        data={"sana": "kissa", "maara": "5"}
    )

    assert response.status_code == 200
    assert "Sana on kirjoitettu oikein!" in response.get_data(as_text=True)
    assert "Tarkoititko kuitenkin" in response.get_data(as_text=True)


def test_kirjoitusvirhe(client):
    response = client.post(
        "/",
        data={"sana": "kisaa", "maara": "5"}
    )

    assert response.status_code == 200
    assert "Sanaa ei löytynyt sanakirjasta." in response.get_data(
        as_text=True
    )

    assert "kisa" in response.get_data(as_text=True)


@pytest.mark.parametrize("maara", [5, 10, 15])
def test_ehdotusten_maaran_valinta(client, maara):
    response = client.post(
        "/",
        data={"sana": "kisaa", "maara": str(maara)}
    )

    assert response.status_code == 200
    assert f'value="{maara}" selected' in response.get_data(as_text=True)


@pytest.mark.parametrize("maara", ["abc", "7"])
def test_virheellinen_ehdotusmaara(client, maara):
    """Virheellinen ehdotusmäärä korvataan oletusarvolla 5."""
    response = client.post(
        "/",
        data={"sana": "kisaa", "maara": maara}
    )

    assert response.status_code == 200
    assert 'value="5" selected' in response.get_data(as_text=True)


def test_puuttuva_ehdotusmaara(client):
    """Puuttuva ehdotusmäärä käyttää oletusarvoa 5."""
    response = client.post(
        "/",
        data={"sana": "kisaa"}
    )

    assert response.status_code == 200
    assert 'value="5" selected' in response.get_data(as_text=True)


def test_oikein_kirjoitettu_sana_ei_ole_ehdotuksissa(client, monkeypatch):
    """Oikein kirjoitettua sanaa ei näytetä korjausehdotuksissa."""
    kutsut = []

    def korvaa_haku(syote, sanat, maara):
        kutsut.append(maara)
        return [
            (0, "kissa"),
            (1, "kisa"),
            (2, "koira")
        ]

    monkeypatch.setattr(
        flask_app,
        "etsi_parhaat_ehdotukset",
        korvaa_haku
    )

    response = client.post(
        "/",
        data={"sana": "kissa", "maara": "5"}
    )

    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert kutsut == [6]
    assert "kisa" in html
    assert "koira" in html