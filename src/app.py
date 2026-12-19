"""Flask-käyttöliittymä sanatarkastajalle."""

from flask import Flask, render_template, request

from dictionary import lue_sanakirja, etsi_parhaat_ehdotukset

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)

# Ladataan sanakirja käynnistyksen yhteydessä
sanat = lue_sanakirja()


@app.route("/", methods=["GET", "POST"])
def index():
    """Käsittelee etusivun pyynnöt."""

    ehdotukset = []
    syote = ""
    virhe = ""
    maara = 5
    sanatarkistus_oikein = False

    if request.method == "POST":
        syote = request.form.get("sana", "").strip().lower()

        try:
            maara = int(request.form.get("maara", 5))
        except ValueError:
            maara = 5

        if maara not in (5, 10, 15):
            maara = 5

        if not syote:
            virhe = "Et kirjoittanut sanaa. Kirjoita sana tarkistettavaksi."

        elif sanat.etsi_sana(syote):
            virhe = "Sana on kirjoitettu oikein!"
            sanatarkistus_oikein = True
            ehdotukset = etsi_parhaat_ehdotukset(syote, sanat, maara + 1)

            # Poistetaan käyttäjän kirjoittama sana ehdotuksista
            ehdotukset = [
                (etaisyys, sana)
                for etaisyys, sana in ehdotukset
                if sana != syote
            ][:maara]

        else:
            virhe = "Sanaa ei löytynyt sanakirjasta."
            ehdotukset = etsi_parhaat_ehdotukset(syote, sanat, maara)

    print("DEBUG sana:", syote)
    print("DEBUG oikein:", sanatarkistus_oikein)
    print("DEBUG ehdotuksia:", len(ehdotukset))

    return render_template(
        "index.html",
        ehdotukset=ehdotukset,
        syote=syote,
        virhe=virhe,
        maara=maara,
        sanatarkistus_oikein=sanatarkistus_oikein
    )


if __name__ == "__main__":
    app.run(debug=True)
    