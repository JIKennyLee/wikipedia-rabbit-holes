"""Explore a single loaded Wikipedia Clickstream graph from the terminal."""

import argparse
from heapq import nsmallest

from build_graph import load_graph
from routes import most_likely_path, reachable_by_clicks, route_probability, shortest_path


def _read_title(prompt):
    return input(prompt).strip().replace(" ", "_")


def _count_label(number, unit):
    return f"{number:,} {unit if number == 1 else unit + 's'}"


def _show_next_hops(graph):
    article = _read_title("Article title: ")
    if article not in graph:
        raise ValueError(f"Article outside the filtered graph: {article}")

    transitions = nsmallest(10, graph.neighbors(article), key=lambda edge: (-edge[1], edge[0]))
    if not transitions:
        print(f"{article} has no retained outgoing transitions.")
        return

    print(f"Top {len(transitions)} next hops from {article}")
    for neighbor, count in transitions:
        print(f"  {neighbor} ({_count_label(count, 'observed click')})")


def _show_routes(graph):
    source = _read_title("Starting article: ")
    target = _read_title("Destination article: ")
    fewest_clicks = shortest_path(graph, source, target)
    if fewest_clicks is None:
        print(f"No route from {source} to {target} in this filtered graph.")
        return

    highest_probability = most_likely_path(graph, source, target)
    routes = (
        ("Fewest clicks (BFS)", fewest_clicks),
        ("Highest probability (Dijkstra)", highest_probability),
    )
    for label, path in routes:
        probability = route_probability(graph, path)
        print(f"{label} — {' -> '.join(path)}")
        print(f"  {_count_label(len(path) - 1, 'click')}, modeled probability {probability * 100:.6g}%")


def _show_reachable(graph):
    source = _read_title("Starting article: ")
    try:
        max_clicks = int(input("Maximum clicks: "))
    except ValueError as error:
        raise ValueError("Enter a positive whole number for maximum clicks.") from error

    layers = reachable_by_clicks(graph, source, max_clicks)
    if not layers:
        print(f"No other articles are reachable from {source} in this filtered graph.")
        return

    for depth, articles in enumerate(layers, start=1):
        examples = ", ".join(nsmallest(5, articles))
        if len(articles) > 5:
            examples = f"{examples}, …"
        print(f"{_count_label(depth, 'click')} — {_count_label(len(articles), 'article')} ({examples})")


def _run_menu(graph):
    actions = {"1": _show_next_hops, "2": _show_routes, "3": _show_reachable}
    while True:
        print(
            "\n1. Show common next hops\n"
            "2. Compare routes\n"
            "3. Explore articles by click distance\n"
            "0. Exit"
        )
        try:
            choice = input("Choose an option: ").strip()
            if choice == "0":
                return
            action = actions.get(choice)
            if action is None:
                print("Choose 1, 2, 3, or 0.")
                continue
            action(graph)
        except ValueError as error:
            print(error)
        except (EOFError, KeyboardInterrupt):
            print()
            return


def main():
    """Load the specified Clickstream data and run the exploration menu."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", help="Path to the gzip-compressed Clickstream TSV")
    parser.add_argument(
        "--min-count", type=int, default=1000, help="Minimum link count (default: 1000)"
    )
    args = parser.parse_args()
    if args.min_count < 1:
        parser.error("--min-count must be a positive integer")

    print("Loading the Clickstream graph…", flush=True)
    try:
        graph = load_graph(args.dataset, args.min_count)
    except (OSError, ValueError, EOFError) as error:
        parser.exit(1, f"Could not load Clickstream data ({error}).\n")

    print(f"Loaded {len(graph):,} articles and {graph.edge_count():,} directed edges.")
    _run_menu(graph)


if __name__ == "__main__":
    main()
