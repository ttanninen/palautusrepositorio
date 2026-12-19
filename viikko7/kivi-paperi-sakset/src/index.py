from pelitehdas import luo_peli


def pelaa_peli(peli):
    while not peli.onko_paattynyt:
        if peli.pelimuoto == "a" and peli.odottava_siirto is not None:
            pelaajan_nimi = peli.tokan_nimi
        else:
            pelaajan_nimi = peli.ekan_nimi

        siirto = input(f"{pelaajan_nimi}, siirtosi: ")
        try:
            tulos = peli.pelaa_siirto(siirto)
        except ValueError:
            break

        if tulos is None:
            continue

        if peli.pelimuoto != "a":
            print(f"Tietokone valitsi: {tulos.tokan_siirto}")
        print(peli.tuomari)

    if peli.voittaja is not None:
        if peli.pelimuoto == "a":
            voittajan_nimi = peli.ekan_nimi if peli.voittaja == "eka" else peli.tokan_nimi
            print(f"{voittajan_nimi} voitti pelin!")
        elif peli.voittaja == "eka":
            print("Voitit pelin!")
        else:
            print("Tietokone voitti pelin.")

    print("Kiitos!")
    print(peli.tuomari)


def kysy_nimi(kehote):
    while True:
        nimi = input(kehote).strip()
        if nimi:
            return nimi
        print("Nimi ei voi olla tyhjä.")


def main():
    while True:
        print("Valitse pelataanko"
              "\n (a) Ihmistä vastaan"
              "\n (b) Tekoälyä vastaan"
              "\n (c) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = input()
        if vastaus not in ("a", "b", "c"):
            break

        ekan_nimi = kysy_nimi("Ensimmäisen pelaajan nimi: ")
        tokan_nimi = (
            kysy_nimi("Toisen pelaajan nimi: ")
            if vastaus == "a"
            else None
        )
        peli = luo_peli(vastaus, ekan_nimi, tokan_nimi)

        print(
            f"{peli.ekan_nimi} pelaa vastaan {peli.tokan_nimi}."
            "\nPeli päättyy, kun jompikumpi saavuttaa viisi voittoa tai pelaaja antaa virheellisen siirron."
            )

        pelaa_peli(peli)


if __name__ == "__main__":
    main()
