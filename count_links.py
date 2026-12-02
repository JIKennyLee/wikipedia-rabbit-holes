import gzip
import sys


def count_link_records(path):
    """Count article-to-article link rows in a compressed Clickstream TSV."""
    link_rows = 0
    with gzip.open(path, "rt", encoding="utf-8") as source:
        for row in source:
            _, _, transition_type, _ = row.rstrip("\r\n").split("\t")
            if transition_type == "link":
                link_rows += 1
    return link_rows


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 count_links.py CLICKSTREAM.tsv.gz")
    print(f"Link records: {count_link_records(sys.argv[1]):,}")
