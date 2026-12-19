from pelitehdas import luo_peli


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

        peli.pelaa()


if __name__ == "__main__":
    main()
