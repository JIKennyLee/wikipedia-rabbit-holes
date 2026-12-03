"""Read directed link transitions from a Wikimedia Clickstream dump."""

import gzip


def iter_link_records(path):
    """Yield (source, target, count) for each link row in the compressed TSV."""
    with gzip.open(path, "rt", encoding="utf-8") as source_file:
        for line in source_file:
            source, target, transition_type, count = line.rstrip("\r\n").split("\t")
            if transition_type == "link":
                yield source, target, int(count)
