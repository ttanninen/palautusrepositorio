import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pelitehdas import TEKOALYN_NIMET, luo_peli


class PelirajapintaTest(unittest.TestCase):
    def test_pelaaja_vastaan_pelaaja_kirjaa_tuloksen_vasta_molempien_siirtojen_jalkeen(self):
        peli = luo_peli("a")

        self.assertIsNone(peli.pelaa_siirto("k"))
        self.assertEqual(peli.tuomari.ekan_pisteet, 0)
        self.assertIsNotNone(peli.odottava_siirto)

        tulos = peli.pelaa_siirto("s")

        self.assertEqual(tulos.voittaja, "eka")
        self.assertEqual(peli.tuomari.ekan_pisteet, 1)
        self.assertIsNone(peli.odottava_siirto)

    def test_tekoalyvuoro_kaytetaan_olemassa_olevan_pelin_kautta(self):
        peli = luo_peli("b")

        tulos = peli.pelaa_siirto("k")

        self.assertEqual(tulos.tokan_siirto, "p")
        self.assertEqual(tulos.voittaja, "toka")
        self.assertEqual(peli.tuomari.tokan_pisteet, 1)

    def test_virheellinen_siirto_ei_muuta_pelin_tilaa(self):
        peli = luo_peli("a")

        with self.assertRaises(ValueError):
            peli.pelaa_siirto("x")

        self.assertIsNone(peli.odottava_siirto)
        self.assertEqual(peli.erat, [])

    def test_pelaa_siirto_kirjaa_kierroksen_samalla_rajapinnalla_suoraan(self):
        peli = luo_peli("a")

        tulos = peli.pelaa_siirto("k", "s")

        self.assertEqual(tulos.voittaja, "eka")
        self.assertEqual(peli.tuomari.ekan_pisteet, 1)

    def test_peli_paattyy_ensimmaisen_pelaajan_viidenteen_voittoon(self):
        peli = luo_peli("a")

        for _ in range(5):
            peli.pelaa_siirto("k", "s")

        self.assertTrue(peli.onko_paattynyt)
        self.assertEqual(peli.voittaja, "eka")
        self.assertEqual(peli.tuomari.ekan_pisteet, 5)
        with self.assertRaisesRegex(ValueError, "Peli on jo päättynyt"):
            peli.pelaa_siirto("k", "s")

    def test_peli_paattyy_myos_toisen_pelaajan_viidenteen_voittoon(self):
        peli = luo_peli("a")

        for _ in range(5):
            peli.pelaa_siirto("s", "k")

        self.assertTrue(peli.onko_paattynyt)
        self.assertEqual(peli.voittaja, "toka")
        self.assertEqual(peli.tuomari.tokan_pisteet, 5)

    def test_tekoaly_saa_satunnaisen_nimen_kahdestakymmenesta_nimesta(self):
        self.assertEqual(len(TEKOALYN_NIMET), 20)
        with patch("pelitehdas.choice", return_value="Kivi-Kalle"):
            peli = luo_peli("b", "Testaaja")

        self.assertEqual(peli.ekan_nimi, "Testaaja")
        self.assertEqual(peli.tokan_nimi, "Kivi-Kalle")


if __name__ == "__main__":
    unittest.main()
