---
name: ui-testaus
description: 'Testaa kivi-paperi-sakset-sovelluksen web-käyttöliittymää selaimessa Playwright MCP:llä. Käytä tätä, kun pyydetään UI- tai käyttöliittymätestausta tai kun web-käyttöliittymään tehdään muutoksia ja ne pitää varmentaa.'
---

## Käynnistys

Suorita komennot projektin juuressa (`viikko7/kivi-paperi-sakset`):

```bash
uv run python src/web.py --host 127.0.0.1 --port 8000
```

Avaa Playwright MCP:llä `http://127.0.0.1:8000`. Portti 8000 on sovelluksen oletusportti. Jos se on varattu, käynnistä sovellus vapaassa portissa ja käytä selaimessa samaa porttia. Pidä palvelin käynnissä testauksen ajan ja pysäytä se testien jälkeen.

## Testaus

Tee testaus oikeassa selaimessa Playwright MCP:n avulla: avaa sivu, tarkastele käyttöliittymää ja käytä lomakkeita sekä siirtopainikkeita selaimen kautta. Älä korvaa käyttöliittymätestausta pelkillä yksikkötesteillä tai HTTP-kutsuilla.

Testaa vähintään:

- Etusivu avautuu ja näyttää kaikki kolme pelimuotoa.
- Pelaajaa vastaan pelaaja -moodissa molemmat nimet vaaditaan. Pelaa kierros molempien pelaajien siirroilla ja varmista, että vuoroteksti, pisteet ja erähistoria päivittyvät.
- Pelaaja vastaan tekoäly- ja pelaaja vastaan parannettu tekoäly -moodeissa peli käynnistyy, tekoälylle näytetään nimi ja pelaajan siirto tuottaa tuloksen sekä päivittää pisteet ja erähistorian.
- Pelaa yksi ottelu loppuun kussakin moodissa. Tarkista, että voittajan ilmoitus näkyy eikä päättyneessä pelissä voi enää tehdä siirtoa.
- Tarkista kahden pisteen johto: pelaa ottelussa tilanteeseen 3–2 ja varmista, että peli jatkuu. Pelaa sitten tilanteeseen 4–2 ja varmista, että peli päättyy ja voittaja ilmoitetaan.
- Tarkista virheellinen siirto: käyttöliittymän painikkeet tarjoavat vain sallitut siirrot, joten lähetä Playwrightin selaimesta `/siirto`-lomake virheellisellä arvolla, kuten `x`. Varmista, että virheilmoitus näkyy ja pistetilanne sekä erähistoria säilyvät ennallaan.

Valitse pelimuodot ja siirrot selaimen käyttöliittymästä. Virheellisen siirron tarkistuksessa käytä samaa selainistuntoa, jotta tulos näkyy käyttöliittymässä.

## Raportointi

Raportoi jokaisen testatun tilanteen tulos erikseen esimerkiksi taulukkona: **tilanne**, **odotettu tulos**, **toteutunut tulos** ja **PASS/FAIL**. Kirjaa pelimuotojen ottelutulokset, tarkistettu 3–2 → 4–2 -päättyminen, virheellisen siirron vaikutus sekä mahdolliset käyttöliittymä- tai selainkonsolin virheet. Kerro myös, jos testiä ei voitu suorittaa tai se jäi kesken.
