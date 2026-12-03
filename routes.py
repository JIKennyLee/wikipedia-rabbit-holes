"""Find minimum-click routes in a directed Clickstream graph."""

import sys
from collections import deque

from build_graph import load_graph


def shortest_path(graph, source, target):
    """Return a fewest-click route, or None when the target is unreachable."""
    for article in (source, target):
        if article not in graph:
            raise ValueError(f"Article outside the filtered graph: {article}")

    queue = deque([source])
    previous = {source: None}
    while queue:
        article = queue.popleft()
        if article == target:
            path = []
            while article is not None:
                path.append(article)
                article = previous[article]
            path.reverse()
            return path

        for neighbor, _ in graph.neighbors(article):
            if neighbor not in previous:
                previous[neighbor] = article
                queue.append(neighbor)

    return None


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit(
            "Usage: python3 routes.py CLICKSTREAM.tsv.gz MIN_COUNT SOURCE TARGET"
        )

    dataset, minimum, source, target = sys.argv[1:]
    try:
        graph = load_graph(dataset, int(minimum))
        path = shortest_path(graph, source, target)
    except ValueError as error:
        raise SystemExit(str(error))

    if path is None:
        print("No route in this filtered graph.")
    else:
        print(" -> ".join(path))
        print(f"Clicks: {len(path) - 1}")
