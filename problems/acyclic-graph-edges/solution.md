## Approach

Fix the ordering of the vertices by their labels and orient every edge from its smaller endpoint to its larger endpoint. Along any directed path the labels strictly increase at every step, so returning to the starting vertex would require a strictly larger label than itself — impossible. Hence the oriented graph is acyclic for every undirected input graph, with no search or exploration needed.

## Complexity Analysis

- **Time Complexity:** O(m)
- **Space Complexity:** O(1) besides the input

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        // Orient every edge from the smaller label to the larger one.
        // Labels strictly increase along any directed path, so the
        // resulting directed graph cannot contain a directed cycle.
        if (a > b) swap(a, b);
        cout << a << ' ' << b << '\n';
    }
}
```
