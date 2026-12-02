# Wikipedia Rabbit Holes

This project compares two routes between English Wikipedia articles: the route with the fewest clicks and the route favored by a model of observed article-to-article transitions.

The first milestone is to load Wikimedia's October 2026 English Wikipedia Clickstream and count the article-to-article link records.

## Run the Clickstream data check

From the directory that contains your repository checkout, download the October 2026 English Wikipedia Clickstream.

```bash
wget https://dumps.wikimedia.org/other/clickstream/2026-10/clickstream-enwiki-2026-10.tsv.gz
```

From the repository root, run:

```bash
python3 count_links.py ../clickstream-enwiki-2026-10.tsv.gz
```

The expected output for this release is `Link records: 21,809,417`.
