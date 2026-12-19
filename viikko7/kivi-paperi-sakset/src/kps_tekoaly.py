from tekoaly import Tekoaly
from kps_pelaa import KiviPaperiSakset


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, ekan_nimi="Pelaaja 1", tokan_nimi="Tietokone"):
        super().__init__("b", ekan_nimi, tokan_nimi)
        self.tekoaly = Tekoaly()

    def _toisen_siirto(self, ensimmaisen_siirto):
        return self.tekoaly.anna_siirto()
