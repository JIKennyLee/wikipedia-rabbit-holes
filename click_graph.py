"""Represent observed Wikipedia article transitions as a directed graph."""


class ClickstreamGraph:
    """Store positive integer counts for directed edges.

    Each edge has both endpoints in the graph. An article with only incoming
    edges has an empty outgoing adjacency list.
    """

    def __init__(self):
        self._outgoing = {}

    def __contains__(self, article):
        return article in self._outgoing

    def add_transition(self, source, target, count):
        """Add observations to the directed edge from source to target."""
        if type(count) is not int or count <= 0:
            raise ValueError("Transition count must be a positive integer.")

        neighbors = self._outgoing.setdefault(source, {})
        neighbors[target] = neighbors.get(target, 0) + count
        self._outgoing.setdefault(target, {})

    def neighbors(self, article):
        """Return a view of (destination, count) pairs for a known article."""
        return self._outgoing[article].items()

    def __len__(self):
        """Return the number of articles in the graph."""
        return len(self._outgoing)

    def edge_count(self):
        """Return the number of distinct directed edges."""
        return sum(len(neighbors) for neighbors in self._outgoing.values())
