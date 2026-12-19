from random import choice

from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly


TEKOALYN_NIMET = (
    "Kivi-Kalle",
    "Paperi-Paavo",
    "Sakset-Saara",
    "Robo-Roope",
    "Teko-Tilda",
    "Algoritmi-Aapo",
    "Bitti-Bella",
    "Pikseli-Pirkko",
    "Logiikka-Lauri",
    "Neuraali-Nelli",
    "Mega-Mikko",
    "Äly-Aino",
    "Taktikko-Taavi",
    "Prosessori-Pekka",
    "Binääri-Bianca",
    "Robo-Riikka",
    "Strategi-Sami",
    "Automaatti-Ada",
    "Voitto-Veera",
    "Koodari-Kimmo",
)


def luo_peli(tyyppi, ekan_nimi="Pelaaja 1", tokan_nimi=None):
    if tyyppi == 'a':
        return KPSPelaajaVsPelaaja(ekan_nimi, tokan_nimi or "Pelaaja 2")
    if tyyppi == 'b':
        return KPSTekoaly(ekan_nimi, choice(TEKOALYN_NIMET))
    if tyyppi == 'c':
        return KPSParempiTekoaly(ekan_nimi, choice(TEKOALYN_NIMET))

    return None
