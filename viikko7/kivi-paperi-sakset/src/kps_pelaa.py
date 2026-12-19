from dataclasses import dataclass
from typing import Literal

from tuomari import Tuomari


@dataclass(frozen=True)
class EranTulos:
    ekan_siirto: str
    tokan_siirto: str
    voittaja: Literal["eka", "toka", "tasapeli"]


class KiviPaperiSakset:
    VOITTOJEN_MAARA = 3

    def __init__(
        self,
        pelimuoto: str,
        ekan_nimi: str = "Pelaaja 1",
        tokan_nimi: str = "Pelaaja 2",
    ):
        self.pelimuoto = pelimuoto
        self.ekan_nimi = ekan_nimi
        self.tokan_nimi = tokan_nimi
        self.tuomari = Tuomari()
        self.odottava_siirto: str | None = None
        self.erat: list[EranTulos] = []

    def pelaa(self):
        while not self.onko_paattynyt:
            ekan_siirto = self._ensimmaisen_siirto()

            if not self._onko_ok_siirto(ekan_siirto):
                break

            if self._toisen_pelaajan_siirto_on_ihminen():
                tokan_siirto = self._toisen_siirto(ekan_siirto)
                if not self._onko_ok_siirto(tokan_siirto):
                    break
                tulos = self.pelaa_siirto(ekan_siirto, tokan_siirto)
            else:
                tulos = self.pelaa_siirto(ekan_siirto)

            if tulos is None:
                break

            if not self._toisen_pelaajan_siirto_on_ihminen():
                print(f"Tietokone valitsi: {tulos.tokan_siirto}")
            print(self.tuomari)

        if self.voittaja is not None:
            if self.pelimuoto == "a":
                voittajan_nimi = "Pelaaja 1" if self.voittaja == "eka" else "Pelaaja 2"
                print(f"{voittajan_nimi} voitti pelin!")
            elif self.voittaja == "eka":
                print("Voitit pelin!")
            else:
                print("Tietokone voitti pelin.")

        print("Kiitos!")
        print(self.tuomari)

    def pelaa_siirto(self, siirto: str, toisen_siirto: str | None = None) -> EranTulos | None:
        if self.onko_paattynyt:
            raise ValueError("Peli on jo päättynyt.")

        if not self._onko_ok_siirto(siirto):
            raise ValueError("Valitse kivi, paperi tai sakset.")

        if self._toisen_pelaajan_siirto_on_ihminen():
            if toisen_siirto is not None:
                ekan_siirto = siirto
                toka_siirto = toisen_siirto
            elif self.odottava_siirto is None:
                self.odottava_siirto = siirto
                return None
            else:
                ekan_siirto = self.odottava_siirto
                toka_siirto = siirto
        else:
            if toisen_siirto is not None:
                raise ValueError("Tässä pelimuodossa vastustajan siirto määräytyy pelissä.")
            ekan_siirto = siirto
            toka_siirto = self._toisen_siirto(ekan_siirto)

        if not self._onko_ok_siirto(toka_siirto):
            raise ValueError("Valitse kivi, paperi tai sakset.")

        self.odottava_siirto = None
        ekan_pisteet = self.tuomari.ekan_pisteet
        tokan_pisteet = self.tuomari.tokan_pisteet
        self.tuomari.kirjaa_siirto(ekan_siirto, toka_siirto)

        if self.tuomari.ekan_pisteet > ekan_pisteet:
            voittaja = "eka"
        elif self.tuomari.tokan_pisteet > tokan_pisteet:
            voittaja = "toka"
        else:
            voittaja = "tasapeli"

        tulos = EranTulos(ekan_siirto, toka_siirto, voittaja)
        self.erat.append(tulos)
        return tulos

    @property
    def voittaja(self) -> Literal["eka", "toka"] | None:
        if self.tuomari.ekan_pisteet >= self.VOITTOJEN_MAARA and self.tuomari.ekan_pisteet - self.tuomari.tokan_pisteet >= 2:
            return "eka"
        if self.tuomari.tokan_pisteet >= self.VOITTOJEN_MAARA and self.tuomari.tokan_pisteet - self.tuomari.ekan_pisteet >= 2:
            return "toka"
        return None

    @property
    def onko_paattynyt(self) -> bool:
        return self.voittaja is not None

    def _ensimmaisen_siirto(self):
        return input(f"{self.ekan_nimi}, siirtosi: ")

    def _toisen_pelaajan_siirto_on_ihminen(self):
        return False

    def _toisen_siirto(self, ensimmaisen_siirto):
        raise Exception("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"
