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

    if request.method == "POST":
        syote = request.form.get("sana", "").strip().lower()

        try:
            maara = int(request.form.get("maara", 5))
        except ValueError:
            maara = 5

        if maara not in (5, 10, 15):
            maara = 5

        if not syote:
            virhe = "Kirjoita ensin sana."

        elif sanat.etsi_sana(syote):
            virhe = "Sana on kirjoitettu oikein!"

        else:
            ehdotukset = etsi_parhaat_ehdotukset(
                syote, sanat, maara
            )

    return render_template(
        "index.html",
        ehdotukset=ehdotukset,
        syote=syote,
        virhe=virhe,
        maara=maara
    )


if __name__ == "__main__":
    app.run(debug=True)
    