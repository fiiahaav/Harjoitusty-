"""Komentorivikäyttöliittymä sanatarkastajalle."""

from dictionary import lue_sanakirja, etsi_parhaat_ehdotukset


def main():
    """
    Käynnistää komentorivikäyttöliittymän.
    Lukee suomenkielisen sanakirjan Trie-tietorakenteeseen,
    vastaanottaa käyttäjän syöttämän sanan ja tulostaa
    lähimmät korjausehdotukset etäisyyksineen.
    """

    sanat = lue_sanakirja()

    syote = input("Anna sana: ")

    ehdotukset = etsi_parhaat_ehdotukset(syote, sanat)

    print("\nTarkoititko:")

    for etaisyys, sana in ehdotukset:
        print(f"{sana} (etäisyys: {etaisyys})")


if __name__ == "__main__":
    main()
