# Wikipedia Rabbit Holes Specification

## What the system does

Wikipedia Rabbit Holes lets a reader explore observed navigation between English
Wikipedia articles in a single terminal session. The program takes a compressed
Clickstream file and a positive minimum transition count (default `1000`), builds
one directed graph and offers three queries.

1. **Common next hops.** Given an article, return up to ten outgoing destinations,
   ranked by descending observed count and then by ascending title. Show each count.
2. **Compare routes.** Given a start and a destination, show a minimum-click route
   and a maximum modeled probability route. Each result includes its title sequence,
   click count and modeled probability. For known endpoints with no directed path,
   report that no route exists in the filtered graph. An article compared with itself
   has a zero-click route with modeled probability 1.
3. **Explore by click distance.** Given a start and a positive maximum number of
   clicks, show each nonempty distance layer up to that limit. Count each article once
   at its earliest reachable layer and show up to five titles from that layer in
   alphabetical order. The starting article is excluded, even if a cycle returns to it.

Article titles are case-sensitive. The menu trims surrounding whitespace and converts
spaces to underscores. A title outside the graph produces an error in the menu, and
the user can try another query. Tied optimal routes may produce any one of the tied
routes.

## Data contract

The reproducible input is the October 2026 English Wikipedia Clickstream. The loader
expects a headerless, UTF-8, gzip-compressed TSV with four fields per row. `prev` is
the source article title for a link row, `curr` is its destination article title,
`type` is the transition type, and `n` is a positive integer observation count.
See the [October 2026 release](https://dumps.wikimedia.org/other/clickstream/2026-10/)
and [Wikimedia’s format and preparation notes](https://meta.wikimedia.org/wiki/Research:Wikipedia_clickstream#Data_Preparation).

The loader streams the file, keeps rows whose `type` equals `link` and whose individual
count is at least the requested threshold, and keeps title strings as supplied. Each
retained `prev → curr` row adds a directed edge with a count. If the same directed pair
occurs in several retained rows, their counts are added. Both endpoints become nodes,
including articles that have only incoming edges. For the October release, the raw
`link` row count is 21,809,417. At a threshold of 1,000, the graph has 159,811 articles
and 259,644 distinct directed edges.

The modeled probability of moving from article `u` to `v` is the count for `u → v`
divided by the sum of counts on all retained outgoing edges from `u`. The probability
of a route is the product of these probabilities. This model assumes each next click
depends only on the current article. The source is a monthly aggregate of adjacent
requests, and Wikimedia suppresses pairs with ten or fewer observations. The project
threshold can remove additional links. As a result, probabilities are conditional on
the retained graph and can change with the threshold. The data cannot establish that
any individual reader followed an entire modeled route.

## Data structure and algorithm decision

I store the click graph as a directed adjacency list, using a dictionary of outgoing
neighbors and counts for each article. Breadth-first search (BFS) finds a minimum-click
route and groups reachable titles by their minimum number of clicks. Weighted routing
uses Dijkstra with a binary min-heap. For an edge with probability `p`, its cost is
`−log(p)`. Costs are nonnegative, and minimizing their sum maximizes the product of
probabilities. The algorithm can finish once the destination is extracted at its
current best cost.

A straightforward alternative is Dijkstra on the same graph with the same edge costs,
but with a linear scan of the pending articles to choose the lowest-cost article at
each step. The two implementations solve the same weighted-routing problem. A linear
scan can be simple for a small frontier. As the frontier grows, each selection examines
every pending article, while the heap selects a minimum with logarithmic removal cost.

Here `N` is the number of input rows, `V` is the number of retained articles, `E` is the
number of distinct retained directed edges, and `d` is the outdegree of the queried
article. For bounded BFS, `Vₕ` is the number of articles reached within the requested
limit and `Eₕ` is the number of edges examined before that limit. The bounds below use
expected constant-time dictionary lookups.

| Operation | Heap-based implementation | Linear-scan alternative |
| --- | --- | --- |
| Stream input and build the graph | `O(N)` time and `O(V + E)` graph space | Same |
| Rank common next hops using a fixed ten-result limit | `O(d)` time | Same |
| Find a minimum-click route | `O(V + E)` worst-case time | Same BFS |
| Find a maximum-probability route | `O(V + E log(E + 1))` worst-case time and `O(V + E)` additional space, allowing stale heap entries | `O(V² + E)` worst-case time and `O(V)` additional space |
| Group bounded reachable articles and select fixed-size previews | `O(Vₕ + Eₕ)` time | Same BFS |

Displaying the probabilities of two returned routes takes time proportional to the
sum of the outdegrees of the articles along those routes, since the totals are
computed from adjacency lists. This reporting step is the same with either weighted
search. The two search objectives can differ on real data. At threshold 1,000, BFS
takes the direct link from `United_States` to `Contiguous_United_States` with modeled
probability about 0.92%. Dijkstra routes through `North_America`, raising it to about
1.46% with two clicks.

For that weighted query, I also ran a linear-scan implementation that chose `min` over
the pending distances and used the same edge costs and stopping rule. Both weighted
implementations returned the route through `North_America`. The scan examined 2,238
pending entries across ten selections. The heap made ten pops and 345 insertions after
initialization. The counts show how often each frontier processes pending entries.
Elapsed time also depends on the cost of those operations and the machine.

## Falsification line

The weighted routing contract is false if the program returns a route with modeled
probability below 72% on the graph in
[`test_most_likely_route_uses_more_clicks`](test_routes.py#L31).
