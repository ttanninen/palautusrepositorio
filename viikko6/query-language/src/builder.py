from matchers import And, Or, Not, All, HasFewerThan, HasAtLeast

class QueryBuilder:
    def __init__(self, matcher=All()):
        self._matcher = matcher

    def build(self):
        return self._matcher