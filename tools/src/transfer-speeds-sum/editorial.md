## Approach

Add the connections one by one from the fastest to the slowest, maintaining connected components with union-find (sizes stored at the roots). When a connection of speed `x` joins two components of sizes `p` and `q`, the `p·q` pairs with one computer in each component become connected for the first time. Their route uses this connection, and all other connections on the route were added earlier, so they are faster. Hence their transfer speed is exactly `x`, and they contribute `x·p·q`. Every pair is counted exactly once, when its two computers first join. The sum can reach about `10^6 · n²/2 ≈ 2·10^16`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting, plus almost-constant union-find operations
- **Space Complexity:** O(n)
