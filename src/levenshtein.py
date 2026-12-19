"""Damerau-Levenshtein-etäisyyden laskenta."""

def laske_etaisyys(sana1, sana2):
    """Laskee kahden markkijonon välisen muokkausetäisyyden."""

    rivit = len(sana1) + 1
    sarakkeet = len(sana2) + 1

    # Luodaan kaksiulotteinen taulukko etäisyyksien tallentamiseen.
    taulukko = []

    for i in range(rivit):
        taulukko.append([0] * sarakkeet)

    # Alustetaan ensimmäinen sarake
    # Arvot kuvaavat tarvittavien poistojen määrää.
    for i in range(rivit):
        taulukko[i][0] = i

    # Alustetaan ensimmäinen rivi
    # Arvot kuvaavat tarvittavien lisäysten määrää.
    for j in range(sarakkeet):
        taulukko[0][j] = j

    # Täytetään taulukko vertaamalla merkkijonojen alkuosia.
    for i in range(1, rivit):
        for j in range(1, sarakkeet):

            # Samat kirjaimet eivät vaadi muokkausta.
            if sana1[i-1] == sana2[j-1]:
                kustannus = 0
            else:
                kustannus = 1

            # Valitaan pienin kustannus poistosta, lisäyksestä ja korvauksesta.
            taulukko[i][j] = min(
                taulukko[i - 1][j] + 1,              # poisto
                taulukko[i][j - 1] + 1,              # lisäys
                taulukko[i - 1][j - 1] + kustannus  # korvaus
            )

            # Tarkistetaan, ovatko vierekkäiset kirjaimet vaihtaneet paikkaa keskenään
            if (
                i > 1
                and j > 1
                and sana1[i - 1] == sana2[j - 2]
                and sana1[i - 2] == sana2[j - 1]
            ):
                taulukko[i][j] = min(
                    taulukko[i][j],
                    taulukko[i-2][j-2] + 1
                )
    # Lopullinen etäisyys löytyy taulukon oikeasta alakulmasta.
    return taulukko[rivit - 1][sarakkeet - 1]

def laske_seuraava_rivi(syote, edellinen_rivi, kirjain):
    """Laskee etäisyystaulukon seuraavan rivin yhdelle kirjaimelle."""

    uusi_rivi = [edellinen_rivi[0] + 1]

    for j in range(1, len(syote) + 1):
        kustannus = 0 if syote[j - 1] == kirjain else 1

        uusi_rivi.append(min(
            uusi_rivi[j - 1] + 1,
            edellinen_rivi[j] + 1,
            edellinen_rivi[j - 1] + kustannus
        ))

    return uusi_rivi
