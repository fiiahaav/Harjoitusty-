"""Trie-tietorakenteen toteutus."""

class TrieNode:
    """Yksittäinen solmu Trie-tietorakenteessa"""

    def __init__(self):
        """Alustaa solmun lapsisolmut ja sanan päättymistiedon."""
        self.lapset = {}
        self.on_sana = False


class Trie:
    """Trie-tietorakenne sanojen tallentamiseen"""

    def __init__(self):
        self.juuri = TrieNode()
        self._sanat = []
        self._indeksi = 0

    def lisaa_sana(self, sana):
        """Lisää sanan Trie-tietorakenteeseen"""

        nykyinen = self.juuri

        for kirjain in sana:
            if kirjain not in nykyinen.lapset:
                nykyinen.lapset[kirjain] = TrieNode()

            nykyinen = nykyinen.lapset[kirjain]

        nykyinen.on_sana = True

    def etsi_sana(self, sana):
        """Etsii sanan Trie-tietorakenteesta"""
        nykyinen = self.juuri

        for kirjain in sana:
            if kirjain not in nykyinen.lapset:
                return False

            nykyinen = nykyinen.lapset[kirjain]

        return nykyinen.on_sana

    def __iter__(self):
        """
        Alustaa Trien sanojen iteroinnin.

        Kerää sanat syvyyshaulla ja palauttaa Trie-olion
        iteraattorina.
        """

        self._sanat = self._hae_sanat(self.juuri)
        self._indeksi = 0
        return self

    def __next__(self):
        """
        Palauttaa seuraavan sanan iteroinnissa.

        Raises:
            StopIteration: Kun kaikki sanat on käyty läpi.

        Returns:
            str: Seuraava Triehen tallennettu sana.
        """

        if self._indeksi >= len(self._sanat):
            raise StopIteration

        sana = self._sanat[self._indeksi]
        self._indeksi += 1

        return sana

    def _hae_sanat(self, solmu, alku=""):
        """Käy Trien sanat läpi syvyyshaulla."""
        sanat = []

        if solmu.on_sana:
            sanat.append(alku)

        for kirjain, lapsi in sorted(solmu.lapset.items()):
            sanat.extend(self._hae_sanat(lapsi, alku + kirjain))

        return sanat

    def __str__(self):
        """Palauttaa Trien rakenteen ja solmujen frekvenssit"""

        osat = []

        def kay_lapi(solmu, alku=""):
            osat.append(f"{alku}:{len(solmu.lapset)}")

            for kirjain, lapsi in sorted(solmu.lapset.items()):
                kay_lapi(lapsi, alku + kirjain)

        kay_lapi(self.juuri)

        return " | ".join(osat)

    def lapset(self, solmu):
        """Palauttaa solmun lapsisolmut."""
        return solmu.lapset.items()
