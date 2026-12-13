# Wikipedia Rabbit Holes

Compare the fewest-click route between two English Wikipedia articles with the route
favored by observed navigation patterns. The terminal menu also ranks common next
hops and explores which articles you can reach within a click limit.

## Set up and run

The commands below use a macOS or Linux shell with Git, Python 3.12 and `curl`.
The app uses the Python standard library. The virtual environment isolates pytest.

```bash
git clone https://github.com/JIKennyLee/wikipedia-rabbit-holes.git
cd wikipedia-rabbit-holes
python3 -m venv ../wikipedia-rabbit-holes-venv
source ../wikipedia-rabbit-holes-venv/bin/activate
python -m pip install pytest==9.2.0
```

Download the October 2026 English Wikipedia Clickstream, about 443 MiB. The download
script puts the compressed file next to the checkout. It reuses a file at that path
if you already have it. [Wikimedia Clickstream release](https://dumps.wikimedia.org/other/clickstream/2026-10/)

```bash
sh download_data.sh
```

From the repository root, run the test suite and start the menu.

```bash
python -m pytest -q
python cli.py ../clickstream-enwiki-2026-10.tsv.gz --min-count 1000
```

All five tests should pass. The release and threshold above should load 159,811
articles and 259,644 directed edges. The program reads the compressed dataset once
at startup, so the menu takes a moment to appear.

## Try the three menu options

1. **Common next hops.** Enter `United States` to see its top observed destinations.
2. **Compare routes.** Enter `United States` and then `Contiguous United States`.
   BFS takes one click at about 0.92% modeled probability. Dijkstra takes two clicks
   through `North America` at about 1.46%.
3. **Explore by click distance.** Enter `United States` and a limit of `2`. The
   results show 127 articles first reached in one click and 1,163 additional articles
   first reached in two clicks. Enter `0` at the main menu to exit.

Use the title capitalization shown in Wikipedia. The menu accepts spaces in place of
underscores. Modeled probabilities use only the outgoing links retained at the chosen
threshold. See the [project specification](SPEC.md) for the data and routing contracts.

## Reproduce the data and routing checks

The first command reports `Link records: 21,809,417`. The second command runs the
test associated with the specification’s falsification line.

```bash
python count_links.py ../clickstream-enwiki-2026-10.tsv.gz
python -m pytest -q test_routes.py::test_most_likely_route_uses_more_clicks
```
