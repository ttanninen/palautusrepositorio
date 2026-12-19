from kps_pelaa import KiviPaperiSakset


class KPSPelaajaVsPelaaja(KiviPaperiSakset):
    def __init__(self, ekan_nimi="Pelaaja 1", tokan_nimi="Pelaaja 2"):
        super().__init__("a", ekan_nimi, tokan_nimi)

    def _toisen_pelaajan_siirto_on_ihminen(self):
        return True

    def _toisen_siirto(self, ensimmaisen_siirto):
        return input(f"{self.tokan_nimi}, siirtosi: ")
