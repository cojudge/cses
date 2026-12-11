## Approach

Build a bipartite graph with one node per city and one per company. From a city, an edge to each company serving it costs that company's ticket price (buying a ticket); from a company node, edges to all its cities cost `0` (riding the ticket to any of them). A trip between two cities of the same company is then a two-edge path costing exactly the ticket price, and switching companies at an intermediate city pays the new company's price, matching the per-trip cost model. Dijkstra's algorithm from city `1` on this graph (which has size linear in the total number of company-city incidences) gives the cheapest cost to every city, with distances in 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + m + Σk) log (n + m))
- **Space Complexity:** O(n + m + Σk)
