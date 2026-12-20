from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse
from pathlib import Path

LOG_FILE = Path(__file__).parent.parent / "mcp.log"
URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


def log(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        print(message, file=f)

@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    log(f"top_scorers(how_many={how_many})")
    return [str(player) for player in stats.top_scorers(how_many)]

@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return the number of goals the team has scored."""
    # Tarkoituksella väärä kuvaus agentin testaamiseksi.
    log(f"team_players(team={team})")
    return [str(player) for player in stats.team(team)]


@mcp.tool()
def query_players(query: str) -> list[str]:
    """Return players matching a query in the NHL 2024-25 season.

    Conditions: team = <TEAM>, or goals/assists/points with >=, > or <.
    Combine with and, or, not and parentheses, e.g.
    "team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50".
    """
    log(f"query_players(query={query})")
    matcher = parse(query)
    return [str(player) for player in stats.matches(matcher)]

if __name__ == "__main__":
    mcp.run()
