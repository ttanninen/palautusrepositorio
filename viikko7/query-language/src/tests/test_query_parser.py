import pytest

from player import Player
from query_parser import parse


def test_parse_team_condition():
    matcher = parse("team = NYR")

    assert matcher.test(Player("Player", "NYR", 0, 0))
    assert not matcher.test(Player("Player", "BOS", 0, 0))


def test_parse_at_least_condition():
    matcher = parse("goals >= 10")

    assert matcher.test(Player("Player", "NYR", 10, 0))
    assert not matcher.test(Player("Player", "NYR", 9, 0))


def test_parse_fewer_than_condition():
    matcher = parse("goals < 10")

    assert matcher.test(Player("Player", "NYR", 9, 0))
    assert not matcher.test(Player("Player", "NYR", 10, 0))


def test_parse_greater_than_condition():
    matcher = parse("goals > 10")

    assert matcher.test(Player("Player", "NYR", 11, 0))
    assert not matcher.test(Player("Player", "NYR", 10, 0))


def test_parse_and_conditions():
    matcher = parse("team = NYR and goals >= 10")

    assert matcher.test(Player("Player", "NYR", 10, 0))
    assert not matcher.test(Player("Player", "BOS", 20, 0))
    assert not matcher.test(Player("Player", "NYR", 9, 0))


def test_parse_or_conditions():
    matcher = parse("team = NYR or goals >= 10")

    assert matcher.test(Player("Player", "NYR", 0, 0))
    assert matcher.test(Player("Player", "BOS", 10, 0))
    assert not matcher.test(Player("Player", "BOS", 9, 0))


def test_and_has_precedence_over_or():
    matcher = parse("team = NYR or team = BOS and goals >= 10")

    assert matcher.test(Player("Player", "NYR", 0, 0))
    assert matcher.test(Player("Player", "BOS", 10, 0))
    assert not matcher.test(Player("Player", "BOS", 9, 0))


def test_not_negates_parenthesized_group():
    matcher = parse("not (team = NYR and goals > 10)")

    assert not matcher.test(Player("Player", "NYR", 11, 0))
    assert matcher.test(Player("Player", "NYR", 10, 0))
    assert matcher.test(Player("Player", "BOS", 11, 0))


def test_parentheses_override_operator_precedence():
    matcher = parse("team = NYR and (goals >= 10 or assists >= 10)")

    assert matcher.test(Player("Player", "NYR", 0, 10))
    assert not matcher.test(Player("Player", "BOS", 10, 10))


def test_parse_example_query():
    matcher = parse("team = NYR and goals >= 10 and goals < 20")

    assert matcher.test(Player("Player", "NYR", 10, 0))
    assert matcher.test(Player("Player", "NYR", 19, 0))
    assert not matcher.test(Player("Player", "NYR", 20, 0))
    assert not matcher.test(Player("Player", "BOS", 15, 0))


@pytest.mark.parametrize(
    "query",
    [
        "",
        "team = NYR and",
        "not (team = NYR",
        "unknown >= 10",
        "goals = 10",
        "goals >=",
    ],
)
def test_invalid_queries_raise_value_error(query):
    with pytest.raises(ValueError):
        parse(query)
