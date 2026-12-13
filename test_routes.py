"""Verify minimum-click and highest-probability routes on small graphs."""

from click_graph import ClickstreamGraph
from routes import most_likely_path, shortest_path


def test_shorter_route_wins():
    graph = ClickstreamGraph()
    graph.add_transition("A", "B", 500)
    graph.add_transition("B", "C", 500)
    graph.add_transition("C", "T", 500)
    graph.add_transition("A", "D", 100)
    graph.add_transition("D", "T", 100)
    assert shortest_path(graph, "A", "T") == ["A", "D", "T"]


def test_reverse_edge_is_unreachable():
    graph = ClickstreamGraph()
    graph.add_transition("A", "B", 100)
    assert shortest_path(graph, "B", "A") is None
    assert most_likely_path(graph, "B", "A") is None


def test_same_article_takes_zero_clicks():
    graph = ClickstreamGraph()
    graph.add_transition("A", "B", 100)
    assert shortest_path(graph, "B", "B") == ["B"]
    assert most_likely_path(graph, "B", "B") == ["B"]


def test_most_likely_route_uses_more_clicks():
    graph = ClickstreamGraph()
    graph.add_transition("A", "T", 20)
    graph.add_transition("A", "C", 80)
    graph.add_transition("C", "T", 90)
    graph.add_transition("C", "Other", 10)

    # The direct route has probability 0.20, versus 0.80 * 0.90 via C.
    assert shortest_path(graph, "A", "T") == ["A", "T"]
    assert most_likely_path(graph, "A", "T") == ["A", "C", "T"]
