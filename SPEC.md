# Wikipedia Rabbit Holes Specification

## Data contract

The input is the October 2026 English Wikipedia Clickstream, distributed by
Wikimedia as a gzip-compressed, tab-separated file.
[Source files](https://dumps.wikimedia.org/other/clickstream/2026-10/)

Each row contains `prev` (source page), `curr` (destination page), `type`
(transition type), and `n` (observed count). The initial data check counts
each row with `type=link` once. It returned 21,809,417 records for this release.

The public release contains aggregate counts for adjacent pages. Wikimedia
filters out source–destination pairs observed ten times or fewer. The planned
route model will use the retained counts to estimate multi-step routes.
