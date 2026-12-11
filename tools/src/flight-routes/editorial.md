## Approach

Generalise Dijkstra: let each city be popped from the priority queue up to `k` times instead of once. Because prices are positive, the `j`-th time a city is popped its key is the price of its `j`-th cheapest route (each cheapest route to a city extends one of the `k` cheapest routes to its predecessor). Ignore pops of cities that were already popped `k` times, and stop once city `n` has been popped `k` times; the keys of those pops are the answer. Equal prices from different routes are separate queue entries, so they are counted separately as required.

## Complexity Analysis

- **Time Complexity:** O(k·m·log(k·m))
- **Space Complexity:** O(k·m)
