from dictionary import lue_sanakirja, etsi_parhaat_ehdotukset


def main():
    sanat = lue_sanakirja()
    print("Sanoja Trie-rakenteessa:", len(list(sanat)))
    print("Trien ensimmäiset sanat:")

    for i, sana in enumerate(sanat):
        print(sana)

        if i == 9:
            break

    syote = input("Anna sana: ")

    ehdotukset = etsi_parhaat_ehdotukset(syote, sanat)

    print("\nTarkoititko:")

    for etaisyys, sana in ehdotukset:
        print(f"{sana} (etäisyys: {etaisyys})")


if __name__ == "__main__":
    main()