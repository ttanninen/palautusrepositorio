import re

from builder import QueryBuilder


_TOKEN = re.compile(r"\s*(>=|[<>=()]|[A-Za-z_][A-Za-z0-9_-]*|-?\d+)")
_NUMERIC_ATTRIBUTES = {"goals", "assists", "points"}


def parse(query):
    tokens = _tokenize(query)
    if not tokens:
        raise ValueError("Query cannot be empty")

    parser = _Parser(tokens)
    matcher = parser.parse_or()
    if parser.has_more():
        raise ValueError(f"Unexpected token: {parser.peek()}")
    return matcher


def _tokenize(query):
    tokens = []
    position = 0

    while position < len(query):
        match = _TOKEN.match(query, position)
        if match is None:
            if query[position:].strip() == "":
                break
            raise ValueError(f"Invalid query syntax at: {query[position:]}")
        tokens.append(match.group(1))
        position = match.end()

    return tokens


class _Parser:
    def __init__(self, tokens):
        self._tokens = tokens
        self._position = 0

    def has_more(self):
        return self._position < len(self._tokens)

    def peek(self):
        return self._tokens[self._position]

    def take(self):
        if not self.has_more():
            raise ValueError("Unexpected end of query")
        token = self.peek()
        self._position += 1
        return token

    def parse_and(self):
        matchers = [self.parse_unary()]
        while self.has_more() and self.peek().lower() == "and":
            self.take()
            matchers.append(self.parse_unary())

        if len(matchers) == 1:
            return matchers[0]
        return QueryBuilder().all_of(*matchers).build()

    def parse_unary(self):
        if self.has_more() and self.peek().lower() == "not":
            self.take()
            return QueryBuilder().not_(self.parse_unary()).build()

        if self.has_more() and self.peek() == "(":
            self.take()
            matcher = self.parse_or()
            if not self.has_more() or self.take() != ")":
                raise ValueError("Missing closing parenthesis")
            return matcher

        return self.parse_condition()

    def parse_or(self):
        matchers = [self.parse_and()]
        while self.has_more() and self.peek().lower() == "or":
            self.take()
            matchers.append(self.parse_and())

        if len(matchers) == 1:
            return matchers[0]
        return QueryBuilder().one_of(*matchers).build()

    def parse_condition(self):
        attribute = self.take()
        operator = self.take()
        value = self.take()

        if attribute == "team" and operator == "=":
            if not value[0].isalpha():
                raise ValueError(f"Invalid team in query: {value}")
            return QueryBuilder().plays_in(value).build()

        if attribute not in _NUMERIC_ATTRIBUTES:
            raise ValueError(f"Invalid query attribute: {attribute}")
        if operator not in {">=", "<", ">"}:
            raise ValueError(f"Invalid operator for numeric attribute: {operator}")

        try:
            number = int(value)
        except ValueError as error:
            raise ValueError(f"Invalid number in query: {value}") from error

        builder = QueryBuilder()
        if operator == ">=":
            builder = builder.has_at_least(number, attribute)
        elif operator == "<":
            builder = builder.has_fewer_than(number, attribute)
        else:
            builder = builder.has_at_least(number + 1, attribute)
        return builder.build()
