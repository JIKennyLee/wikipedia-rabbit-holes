"""Build a directed graph from filtered Wikipedia Clickstream records."""

import sys

from click_graph import ClickstreamGraph
from clickstream import iter_link_records


def load_graph(path, min_count):
    """Build a graph from link rows with counts of at least min_count."""
    if min_count < 1:
        raise ValueError("MIN_COUNT must be a positive integer.")

    graph = ClickstreamGraph()
    for source, target, count in iter_link_records(path):
        if count >= min_count:
            graph.add_transition(source, target, count)
    return graph


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 build_graph.py CLICKSTREAM.tsv.gz MIN_COUNT")

    try:
        min_count = int(sys.argv[2])
    except ValueError:
        raise SystemExit("MIN_COUNT must be a positive integer.")

    if min_count < 1:
        raise SystemExit("MIN_COUNT must be a positive integer.")

    graph = load_graph(sys.argv[1], min_count)
    print(f"Minimum observed count: {min_count:,}")
    print(f"Articles: {len(graph):,}")
    print(f"Directed edges: {graph.edge_count():,}")
