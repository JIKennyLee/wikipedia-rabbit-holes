"""Verify minimum-click routes on small directed graphs."""

from click_graph import ClickstreamGraph
from routes import shortest_path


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


def test_same_article_takes_zero_clicks():
    graph = ClickstreamGraph()
    graph.add_transition("A", "B", 100)
    assert shortest_path(graph, "B", "B") == ["B"]
