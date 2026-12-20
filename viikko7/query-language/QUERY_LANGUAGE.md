# Kyselykieli

Kyselykielen avulla voi muodostaa pelaajahakuja tekstimuodossa. `parse` muuntaa kyselymerkkijonon matcher-olioksi, jonka voi antaa suoraan `Statistics.matches`-metodille.

```python
from player_reader import PlayerReader
from statistics import Statistics
from query_parser import parse

reader = PlayerReader("https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt")
stats = Statistics(reader)
matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

Tämä hakee NYR:n pelaajat, joilla on 10–19 maalia.

## Syntaksi

Kysely koostuu yhdestä tai useammasta ehdosta:

| Ehto | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = XXX` | Pelaajan joukkue on täsmälleen `XXX`. | `team = NYR` |
| `<attribuutti> >= <luku>` | Attribuutin arvo on vähintään luku. | `goals >= 10` |
| `<attribuutti> < <luku>` | Attribuutin arvo on lukua pienempi. | `assists < 20` |
| `<attribuutti> > <luku>` | Attribuutin arvo on lukua suurempi. | `points > 50` |

Numeeriset attribuutit ovat `goals`, `assists` ja `points`. `points` on laskettu ominaisuus: maalien ja syöttöjen summa. Joukkue-ehdossa tuettu vertailu on `=`, ja numeerisissa ehdoissa tuettuja vertailuja ovat `>=`, `<` ja `>`.

Ehtoja voi yhdistää sanoilla `and` ja `or`. `not` kieltää seuraavan ehdon tai sulkeissa olevan ehtoryhmän:

```text
team = NYR and goals >= 10
team = NYR or team = BOS
not (team = NYR and goals > 10)
```

Operaattorien etusija on `not`, sitten `and` ja lopuksi `or`. Sulkeilla voi ryhmitellä ehdot ja muuttaa laskentajärjestystä. Esimerkiksi:

```text
team = NYR or team = BOS and goals >= 10
```

tarkoittaa `team = NYR or (team = BOS and goals >= 10)`.

`>`-vertailu toimii kokonaislukutilastoilla: esimerkiksi `goals > 10` muunnetaan muotoon `goals >= 11`. Virheellinen syntaksi, tuntematon attribuutti tai tueton vertailu aiheuttaa `ValueError`-poikkeuksen.

## Miten toteutus toimii

`parse`-funktio tokenisoi kyselyn ja rekursiivinen parseri kokoaa lausekkeen operaattorien etusijan mukaisesti. Yksittäiset ehdot ja niiden looginen yhdistely rakennetaan olemassa olevan `QueryBuilder`-luokan kautta. Parseri ei toteuta matcherien vertailu- tai loogista toimintaa uudelleen.

```mermaid
flowchart LR
    Q["Kyselymerkkijono"] --> T["Tokenisointi"]
    T --> P["Parseri<br/>not → and → or"]
    P --> B["QueryBuilder"]
    B --> M["Matcher-puu<br/>And / Or / Not / ehdot"]
    M --> S["Statistics.matches"]
    S --> R["Täsmäävät Player-oliot"]
```

Parseri muuntaa atomiset ehdot builder-kutsuiksi:

- `team = NYR` → `QueryBuilder.plays_in("NYR")`
- `goals >= 10` → `QueryBuilder.has_at_least(10, "goals")`
- `goals < 20` → `QueryBuilder.has_fewer_than(20, "goals")`
- `A and B` → `QueryBuilder.all_of(A, B)`
- `A or B` → `QueryBuilder.one_of(A, B)`
- `not A` → `QueryBuilder.not_(A)`

Sulkeissa oleva lauseke parsitaan ensin kokonaisuudessaan ja palautetaan sitten ympäröivän lausekkeen osaksi. Builder palauttaa `build()`-kutsulla matcher-olion. `Statistics.matches` käy pelaajat läpi ja valitsee ne, joille matcher-olion `test(player)` palauttaa toden.

Esimerkiksi kysely `team = NYR or team = BOS and goals >= 10` muodostuu näin:

```mermaid
flowchart TD
    O["Or"] --> N["PlaysIn(NYR)"]
    O --> A["And"]
    A --> B["PlaysIn(BOS)"]
    A --> G["HasAtLeast(10, goals)"]
```

Suorita esimerkkiohjelma ja yksikkötestit harjoituksen hakemistosta:

```bash
uv run python src/index.py
uv run pytest
```
