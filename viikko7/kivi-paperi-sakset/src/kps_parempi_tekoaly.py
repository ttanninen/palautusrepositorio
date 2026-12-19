from tekoaly_parannettu import TekoalyParannettu
from kps_pelaa import KiviPaperiSakset


class KPSParempiTekoaly(KiviPaperiSakset):
    def __init__(self, ekan_nimi="Pelaaja 1", tokan_nimi="Tietokone"):
        super().__init__("c", ekan_nimi, tokan_nimi)
        self.tekoaly = TekoalyParannettu(10)

    def _toisen_siirto(self, ensimmaisen_siirto):
        tokan_siirto = self.tekoaly.anna_siirto()
        self.tekoaly.aseta_siirto(ensimmaisen_siirto)

        return tokan_siirto
