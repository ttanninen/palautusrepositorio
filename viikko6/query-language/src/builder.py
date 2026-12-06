from matchers import And, Or, Not, All, PlaysIn, HasFewerThan, HasAtLeast

class QueryBuilder:
    def __init__(self, matcher=All()):
        self._matcher = matcher

    def build(self):
        return self._matcher

    def plays_in(self, team):
        return QueryBuilder(And(self._matcher, PlaysIn(team)))

    def has_at_least(self, value, attr):
        return QueryBuilder(And(self._matcher, HasAtLeast(value, attr)))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(And(self._matcher, HasFewerThan(value, attr)))

    def one_of(self, *matchers):
        return QueryBuilder(And(self._matcher, Or(*matchers)))

    def all_of(self, *matchers):
        return QueryBuilder(And(self._matcher, *matchers))

    def not_(self, matcher):
        return QueryBuilder(And(self._matcher, Not(matcher)))
