import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import call, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from index import pelaa_peli
from pelitehdas import luo_peli


class KomentoriviTest(unittest.TestCase):
    def test_kaksinpelissa_kaytetaan_pelaajien_nimia_ja_voittoviestia(self):
        peli = luo_peli("a", "Anni", "Bertta")
        tuloste = StringIO()

        with patch("builtins.input", side_effect=["k", "s"] * 3) as syote:
            with redirect_stdout(tuloste):
                pelaa_peli(peli)

        self.assertEqual(
            syote.call_args_list,
            [
                call("Anni, siirtosi: "),
                call("Bertta, siirtosi: "),
            ] * 3,
        )
        self.assertIn("Anni voitti pelin!", tuloste.getvalue())


if __name__ == "__main__":
    unittest.main()
