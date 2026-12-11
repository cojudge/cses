## Approach

For a city without a shop, the answer is the distance to its nearest shop, which a multi-source BFS from all shops computes. A city with a shop must ignore its own shop and needs the nearest shop with a different origin. So run the BFS on pairs (city, origin shop) and allow every city to be reached by at most two distinct origins. BFS processes pairs in non-decreasing distance, so the first two distinct origins that reach a city are its two nearest shops. A city with a shop takes the one that is not itself; other cities take the first. Each city is expanded at most twice, so the search stays linear. Cities with no other shop in their component get `-1`.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
