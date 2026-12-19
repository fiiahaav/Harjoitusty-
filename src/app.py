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
    """
    Käsittelee Flask-käyttöliittymän etusivun pyynnöt.
    GET-pyyntö näyttää tyhjän hakulomakkeen.

    POST-pyyntö tarkistaa käyttäjän syöttämän sanan.
    Jos sana löytyy sanakirjasta, käyttäjälle ilmoitetaan
    sen olevan oikein kirjoitettu ja näytetään muita
    samankaltaisia sanoja.

    Jos sanaa ei löydy, ohjelma hakee lähimmät
    korjausehdotukset Damerau-Levenshtein-etäisyydellä.

    Tyhjän syötteen tapauksessa näytetään ilmoitus.
    """

    ehdotukset = []
    syote = ""
    virhe = ""
    maara = 5
    sanatarkistus_oikein = False

    if request.method == "POST":
        syote = request.form.get("sana", "").strip().lower()

        # Tarkistetaan käyttäjän valitsema ehdotusten määrä.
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

            # Haetaan yksi ylimääräinen ehdotus, koska alkuperäinen sana poistetaan tuloksista.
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

    