"""Find fewest-click and highest-probability routes in a Clickstream graph."""

import sys
from collections import deque
from heapq import heappop, heappush
from itertools import count
from math import inf, log

from build_graph import load_graph


def _validate_endpoints(graph, source, target):
    for article in (source, target):
        if article not in graph:
            raise ValueError(f"Article outside the filtered graph: {article}")


def _reconstruct_path(previous, article):
    path = []
    while article is not None:
        path.append(article)
        article = previous[article]
    path.reverse()
    return path


def shortest_path(graph, source, target):
    """Return a fewest-click route, or None when the target is unreachable."""
    _validate_endpoints(graph, source, target)

    queue = deque([source])
    previous = {source: None}
    while queue:
        article = queue.popleft()
        if article == target:
            return _reconstruct_path(previous, article)

        for neighbor, _ in graph.neighbors(article):
            if neighbor not in previous:
                previous[neighbor] = article
                queue.append(neighbor)

    return None


def most_likely_path(graph, source, target):
    """Return a route with maximum modeled probability, or None if unreachable.

    Each transition probability is its count divided by the total count of
    retained outgoing edges from the same article. The route probability is
    the product of its transition probabilities.
    """
    _validate_endpoints(graph, source, target)

    order = count()
    frontier = [(0.0, next(order), source)]
    best_cost = {source: 0.0}
    previous = {source: None}

    while frontier:
        cost, _, article = heappop(frontier)
        if cost > best_cost[article]:
            continue
        if article == target:
            return _reconstruct_path(previous, article)

        neighbors = graph.neighbors(article)
        if not neighbors:
            continue
        log_total = log(sum(transition_count for _, transition_count in neighbors))
        for neighbor, transition_count in neighbors:
            # -log(count / total) turns a product of probabilities into a sum.
            edge_cost = log_total - log(transition_count)
            candidate = cost + edge_cost
            if candidate >= best_cost.get(neighbor, inf):
                continue

            best_cost[neighbor] = candidate
            previous[neighbor] = article
            heappush(frontier, (candidate, next(order), neighbor))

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
