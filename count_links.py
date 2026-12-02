"""Count article-to-article link records in a Clickstream dump."""

import sys

from clickstream import iter_link_records


def count_link_records(path):
    """Return the number of link records in the compressed TSV."""
    return sum(1 for _ in iter_link_records(path))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 count_links.py CLICKSTREAM.tsv.gz")
    print(f"Link records: {count_link_records(sys.argv[1]):,}")
