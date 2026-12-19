import argparse
from dataclasses import dataclass
from http import HTTPStatus
from http.cookies import CookieError, SimpleCookie
from http.server import BaseHTTPRequestHandler, HTTPServer
from html import escape
from secrets import token_urlsafe
from threading import RLock
from urllib.parse import parse_qs

from kps_pelaa import KiviPaperiSakset
from pelitehdas import luo_peli


SIIRROT = {
    "k": "Kivi",
    "p": "Paperi",
    "s": "Sakset",
}

PELIMUODOT = {
    "a": "Pelaaja vastaan pelaaja",
    "b": "Pelaaja vastaan tekoäly",
    "c": "Pelaaja vastaan parannettu tekoäly",
}


@dataclass
class SelainIstunto:
    peli: KiviPaperiSakset | None = None
    viesti: str | None = None


ISTUNNOT: dict[str, SelainIstunto] = {}
ISTUNTOJEN_LUKKO = RLock()


def _sivu(istunto: SelainIstunto, virhe: str | None = None) -> str:
    ilmoitus = virhe or istunto.viesti
    osat = [
        "<!doctype html>",
        '<html lang="fi">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>Kivi, paperi, sakset</title>",
        "<style>",
        ":root{font-family:system-ui,sans-serif;color:#20232b;background:#f3f5f8}",
        "body{margin:0;padding:2rem 1rem}",
        "main{max-width:680px;margin:auto;padding:2rem;background:white;border-radius:1rem;"
        "box-shadow:0 12px 35px #18283a18}",
        "h1{margin-top:0;color:#263b65}",
        "form{margin:1rem 0}",
        "label{display:block;margin-bottom:.5rem;font-weight:600}",
        "select,button{font:inherit}",
        "select{padding:.65rem;border:1px solid #aeb8c7;border-radius:.5rem}",
        ".moves{display:flex;flex-wrap:wrap;gap:.75rem}",
        "button{padding:.75rem 1rem;border:0;border-radius:.55rem;background:#315da8;color:white;"
        "cursor:pointer}",
        "button:hover{background:#244982}",
        ".secondary{background:#596579}",
        ".notice{padding:.75rem 1rem;background:#fff2d6;border-radius:.5rem}",
        ".score{font-size:1.15rem;font-weight:700}",
        "li{margin:.5rem 0}",
        "@media(max-width:480px){body{padding:1rem .5rem}main{padding:1.25rem}}",
        "</style>",
        "</head>",
        "<body><main>",
        "<h1>Kivi, paperi, sakset</h1>",
        "<p>Valitse siirtosi ja pelaa tuttu peli selaimessa.</p>",
    ]

    if ilmoitus:
        osat.append(f'<p class="notice" role="status">{escape(ilmoitus)}</p>')

    if istunto.peli is None:
        osat.extend(
            [
                '<form method="post" action="/aloita">',
                '<label for="pelimuoto">Valitse pelimuoto</label>',
                '<select id="pelimuoto" name="pelimuoto">',
            ]
        )
        osat.extend(
            f'<option value="{avain}">{nimi}</option>'
            for avain, nimi in PELIMUODOT.items()
        )
        osat.extend(
            [
                "</select>",
                '<label for="ekan_nimi">Ensimmäisen pelaajan nimi</label>',
                '<input id="ekan_nimi" name="ekan_nimi" type="text" required>',
                '<div id="toinen-pelaaja">',
                '<label for="tokan_nimi">Toisen pelaajan nimi</label>',
                '<input id="tokan_nimi" name="tokan_nimi" type="text">',
                "</div>",
                '<p id="tekoaly-huomio">Tekoälylle arvotaan nimi automaattisesti.</p>',
                '<button type="submit">Aloita peli</button>',
                "</form>",
                "<script>",
                'const pelimuoto = document.getElementById("pelimuoto");',
                'const toinenPelaaja = document.getElementById("toinen-pelaaja");',
                'const tokanNimi = document.getElementById("tokan_nimi");',
                "function paivitaNimikentat() {",
                '  const kaksinpeli = pelimuoto.value === "a";',
                "  toinenPelaaja.hidden = !kaksinpeli;",
                "  tokanNimi.required = kaksinpeli;",
                "}",
                'pelimuoto.addEventListener("change", paivitaNimikentat);',
                "paivitaNimikentat();",
                "</script>",
            ]
        )
    else:
        peli = istunto.peli
        eka_nimi = peli.ekan_nimi
        toka_nimi = peli.tokan_nimi
        osat.extend(
            [
                f"<h2>{escape(PELIMUODOT[peli.pelimuoto])}</h2>",
                f"<p>{escape(eka_nimi)} vastaan {escape(toka_nimi)}</p>",
                '<p class="score">Pelitilanne: '
                f"{peli.tuomari.ekan_pisteet} - {peli.tuomari.tokan_pisteet}"
                f" &nbsp; Tasapelit: {peli.tuomari.tasapelit}</p>",
            ]
        )

        if peli.onko_paattynyt:
            voittajan_nimi = eka_nimi if peli.voittaja == "eka" else toka_nimi
            osat.append(
                '<p class="notice" role="status">'
                f"{escape(voittajan_nimi)} voitti pelin viidellä voitolla.</p>"
            )
        else:
            if peli.pelimuoto == "a" and peli.odottava_siirto is not None:
                osat.append(f"<p>{escape(toka_nimi)}, valitse siirtosi.</p>")
            else:
                osat.append(f"<p>{escape(eka_nimi)}, valitse siirtosi.</p>")

            osat.append('<form method="post" action="/siirto" class="moves">')
            for siirto, nimi in SIIRROT.items():
                osat.append(
                    f'<button type="submit" name="siirto" value="{siirto}">{nimi}</button>'
                )
            osat.append("</form>")

        osat.extend(
            [
                '<form method="post" action="/uusi">',
                '<button type="submit" class="secondary">Aloita uusi peli</button>',
                "</form>",
            ]
        )

        if peli.erat:
            osat.append("<h2>Erät</h2><ol reversed>")
            for era in reversed(peli.erat):
                if era.voittaja == "tasapeli":
                    tulos = "Tasapeli"
                elif era.voittaja == "eka":
                    tulos = f"{eka_nimi} voitti"
                else:
                    tulos = f"{toka_nimi} voitti"
                osat.append(
                    "<li>"
                    f"{escape(eka_nimi)}: {SIIRROT[era.ekan_siirto]} — "
                    f"{escape(toka_nimi)}: {SIIRROT[era.tokan_siirto]}. {escape(tulos)}."
                    "</li>"
                )
            osat.append("</ol>")

    osat.extend(["</main></body></html>"])
    return "\n".join(osat)


class KPSHandler(BaseHTTPRequestHandler):
    def _selainistunto(self) -> tuple[str, SelainIstunto]:
        cookies = SimpleCookie()
        try:
            cookies.load(self.headers.get("Cookie", ""))
        except CookieError:
            pass

        cookie = cookies.get("kps_session")
        istuntoavain = cookie.value if cookie else ""
        with ISTUNTOJEN_LUKKO:
            if istuntoavain not in ISTUNNOT:
                istuntoavain = token_urlsafe(32)
                ISTUNNOT[istuntoavain] = SelainIstunto()
            return istuntoavain, ISTUNNOT[istuntoavain]

    def _vastaa_sivulla(
        self,
        istuntoavain: str,
        istunto: SelainIstunto,
        status: HTTPStatus = HTTPStatus.OK,
        virhe: str | None = None,
    ) -> None:
        runko = _sivu(istunto, virhe).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(runko)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Set-Cookie", f"kps_session={istuntoavain}; Path=/; HttpOnly; SameSite=Lax")
        self.end_headers()
        self.wfile.write(runko)

    def do_GET(self) -> None:
        if self.path != "/":
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        with ISTUNTOJEN_LUKKO:
            istuntoavain, istunto = self._selainistunto()
            self._vastaa_sivulla(istuntoavain, istunto)
            istunto.viesti = None

    def do_POST(self) -> None:
        try:
            pituus = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_error(HTTPStatus.BAD_REQUEST)
            return

        if pituus < 0 or pituus > 8192:
            self.send_error(HTTPStatus.BAD_REQUEST)
            return

        try:
            tiedot = parse_qs(
                self.rfile.read(pituus).decode("utf-8"),
                keep_blank_values=True,
                max_num_fields=4,
            )
        except (UnicodeDecodeError, ValueError):
            self.send_error(HTTPStatus.BAD_REQUEST)
            return

        with ISTUNTOJEN_LUKKO:
            istuntoavain, istunto = self._selainistunto()
            if self.path == "/aloita":
                pelimuoto = tiedot.get("pelimuoto", [""])[0]
                if pelimuoto not in PELIMUODOT:
                    istunto.viesti = "Valitse jokin tarjolla olevista pelimuodoista."
                else:
                    ekan_nimi = tiedot.get("ekan_nimi", [""])[0].strip()
                    tokan_nimi = tiedot.get("tokan_nimi", [""])[0].strip()
                    if not ekan_nimi:
                        istunto.viesti = "Syötä ensimmäisen pelaajan nimi."
                    elif pelimuoto == "a" and not tokan_nimi:
                        istunto.viesti = "Syötä toisen pelaajan nimi."
                    else:
                        peli = luo_peli(pelimuoto, ekan_nimi, tokan_nimi)
                        if peli is None:
                            istunto.viesti = "Tuntematon pelimuoto."
                        else:
                            istunto.peli = peli
                            istunto.viesti = "Peli aloitettu."
            elif self.path == "/uusi":
                istunto.peli = None
                istunto.viesti = "Valitse pelimuoto aloittaaksesi uuden pelin."
            elif self.path == "/siirto":
                if istunto.peli is None:
                    istunto.viesti = "Aloita peli ennen siirron tekemistä."
                else:
                    siirto = tiedot.get("siirto", [""])[0]
                    try:
                        tulos = istunto.peli.pelaa_siirto(siirto)
                    except ValueError as virhe:
                        istunto.viesti = str(virhe)
                    else:
                        if tulos is None:
                            istunto.viesti = f"{istunto.peli.ekan_nimi}: siirto tallennettu."
                        elif tulos.voittaja == "tasapeli":
                            istunto.viesti = "Erä päättyi tasapeliin."
                        elif tulos.voittaja == "eka":
                            istunto.viesti = f"{istunto.peli.ekan_nimi} voitti erän!"
                        else:
                            istunto.viesti = f"{istunto.peli.tokan_nimi} voitti erän!"
            else:
                self.send_error(HTTPStatus.NOT_FOUND)
                return

            self.send_response(HTTPStatus.SEE_OTHER)
            self.send_header("Location", "/")
            self.send_header(
                "Set-Cookie",
                f"kps_session={istuntoavain}; Path=/; HttpOnly; SameSite=Lax",
            )
            self.end_headers()

    def log_message(self, format: str, *args: object) -> None:
        super().log_message(format, *args)


def main() -> None:
    parser = argparse.ArgumentParser(description="Kivi-paperi-sakset selaimessa")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    palvelin = HTTPServer((args.host, args.port), KPSHandler)
    print(f"Avaa selainosoite http://{args.host}:{args.port}")
    try:
        palvelin.serve_forever()
    except KeyboardInterrupt:
        print("\nPalvelin pysäytetään.")
    finally:
        palvelin.server_close()


if __name__ == "__main__":
    main()
