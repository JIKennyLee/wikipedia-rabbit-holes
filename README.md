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

## Explore the Clickstream

From the repository root, start the menu with the downloaded data file.

```bash
python3 cli.py ../clickstream-enwiki-2026-10.tsv.gz --min-count 1000
```

The menu loads the graph once. You can switch between three ways to explore it.

1. **Common next hops** lists the most frequently observed transitions out of one article.
2. **Compare routes** shows the fewest-click route and the route with the highest modeled
   probability, along with the click count and modeled probability of each route.
3. **Explore by click distance** reports how many articles first become reachable at each
   distance up to your limit, with a few examples per distance.

Enter article titles with the capitalization used in the dataset. Spaces in titles are
converted to underscores. The transition model uses only the outgoing links retained at
the chosen minimum count.
