# Copilot instructions for the query-language exercise

## Project context

This is a standalone Python exercise in `viikko6/query-language`. It builds fluent, composable player matchers and applies them to NHL statistics fetched from a remote text endpoint.

## Setup and commands

Run commands from this exercise directory:

```bash
cd viikko6/query-language
uv sync --group dev
```

The project requires Python 3.14 or newer and has no runtime dependencies.

Run tests:

```bash
uv run pytest
uv run pytest src/tests/test_query_parser.py::test_parse_example_query
```

Run the demonstration:

```bash
uv run python src/index.py
```

There is no build or lint command configured.

The entry point fetches live data from a URL, so it requires network access.

## Architecture

- `src/index.py` wires `PlayerReader` and `Statistics`, parses a string query, then prints matching players.
- `src/player_reader.py` downloads semicolon-separated player rows and creates `Player` objects.
- `src/player.py` defines player fields and the computed `points` property.
- `src/statistics.py` exposes search, team filtering, top-scorer sorting, and matcher filtering.
- `src/matchers.py` implements the matcher classes. Every matcher used by `Statistics.matches` exposes `test(player)`.
- `src/builder.py` accumulates matchers behind the fluent `QueryBuilder` API.
- `src/query_parser.py` parses string expressions and builds matchers through `QueryBuilder`.
- `src/tests/test_query_parser.py` tests the query parser.

`Statistics.matches(matcher)` filters the loaded player list by calling `matcher.test(player)`. `QueryBuilder` methods append an `And`-composed matcher and return a new builder; `build()` returns the accumulated matcher. `And` requires all children to pass, `Or` requires one child to pass, and `All` always passes.

## Conventions

- Keep direct sibling imports, for example `from player_reader import PlayerReader`, and run modules through `uv run python src/...`.
- Add new matchers in `src/matchers.py` with a `test(self, player)` method.
- Attribute-based matchers should use `getattr(player, attr)` consistently with `HasAtLeast` and `HasFewerThan`.
- Preserve fluent builder behavior: append to the existing matcher, return a new `QueryBuilder`, and return the final matcher through `build()`.
- The string query grammar supports `team = XXX`, numeric `>=`, `<`, and `>` conditions, combined with `and`, `or`, `not`, and parentheses. Keep boolean composition in `QueryBuilder`; do not duplicate matcher behavior in the parser.
- `not` binds more tightly than `and`, which binds more tightly than `or`. `>` uses the existing `has_at_least` builder method with the next integer threshold because player statistics are integers.
- `PlayerReader` reads semicolon-separated fields and currently uses indexes 0 (name), 1 (team), 3 (goals), and 4 (assists); preserve this mapping unless the input format changes.
