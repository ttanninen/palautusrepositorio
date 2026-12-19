# Ohjeet projektiin

## Projektin käyttö

- Tämä on `uv`-projekti. Python-versio on määritelty `.python-version`-tiedostossa ja projektin riippuvuudet `pyproject.toml`- sekä `uv.lock`-tiedostoissa.
- Asenna tai synkronoi ympäristö komennolla `uv sync`.
- Käynnistä selainkäyttöliittymä projektin juuresta komennolla `uv run python src/web.py` ja avaa `http://127.0.0.1:8000`.
- Komentoriviversion voi edelleen käynnistää komennolla `uv run python src/index.py`.
- Älä muuta riippuvuuksia tai lukitustiedostoa ilman tarvetta.

## Toteutusperiaatteet

- Hyödynnä olemassa olevaa koodia mahdollisimman paljon. Älä toteuta pelilogiikkaa uudelleen.
- Pelin siirto- ja pisteytyslogiikka ovat luokassa `KiviPaperiSakset` (`src/kps_pelaa.py`). `pelaa_siirto` on käyttöliittymistä riippumaton rajapinta yhdelle siirrolle/kierrokselle; komentorivi ja web-käyttöliittymä käyttävät sitä.
- Käyttöliittymät hoitavat vain syötteen ja tulosten esittämisen. Älä siirrä pelin sääntöjä, vuoronhallintaa tai tulosten kirjaamista käyttöliittymäkoodiin.
- Käytä tulosten ja pisteiden käsittelyyn `Tuomari`-luokkaa (`src/tuomari.py`).
- Käytä olemassa olevia tekoälytoteutuksia (`src/tekoaly.py` ja `src/tekoaly_parannettu.py`) ja niiden pelikohtaisia sovittimia (`src/kps_tekoaly.py` ja `src/kps_parempi_tekoaly.py`).
- Pelityyppien luonti kuuluu `luo_peli`-funktiolle (`src/pelitehdas.py`), ja ohjelman käynnistys `src/index.py`-tiedostolle. Laajenna näitä rakenteita sen sijaan, että kopioisit niiden toimintaa.
- Säilytä nykyiset luokat, metodit ja suomenkieliset nimitykset. Tee vain pyydetyn ominaisuuden vaatimat muutokset.

## Tarkistus

- Aja testit komennolla `uv run python -m unittest discover -s tests`.
- Aja web-käyttöliittymän Robot Framework -testit komennolla `uv run robot tests/robot`.
- Testaa käyttöliittymä tarvittaessa käynnistämällä se komennolla `uv run python src/web.py` ja tarkistamalla selainkäyttö.
