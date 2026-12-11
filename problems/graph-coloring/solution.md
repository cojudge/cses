## Approach

Each colour class of a proper colouring is an independent set, so we need to partition the nodes into the fewest independent sets. With `n ≤ 16` we can use dynamic programming over subsets. First mark every independent subset (a set is independent if removing one node leaves an independent set and that node has no neighbour in the rest). Then `colors[S]`, the minimum number of colours for the induced subgraph on `S`, is `1 + min colors[S \ I]` over independent sets `I ⊆ S`. Requiring `I` to contain the lowest node of `S` avoids trying the same partition in different orders. Enumerating all submasks of all masks costs `3^n ≈ 4.3·10^7` steps. Remember the chosen class for each mask and peel the classes off from the full set to recover an optimal colouring.

## Complexity Analysis

- **Time Complexity:** O(3^n)
- **Space Complexity:** O(2^n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> neighbours(n, 0);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        a--, b--;
        neighbours[a] |= 1 << b;
        neighbours[b] |= 1 << a;
    }
    int all = (1 << n) - 1;

    // independent[S]: no edge inside S (built from S without its highest node).
    vector<char> independent(all + 1, 0);
    independent[0] = 1;
    for (int s = 1; s <= all; s++) {
        int top = 31 - __builtin_clz(s), rest = s ^ (1 << top);
        independent[s] = independent[rest] && !(neighbours[top] & rest);
    }

    // colors[S] = minimum number of colours for the nodes in S. Some colour class contains the
    // lowest node of S, so try every independent set containing that node.
    const int INF = 1e9;
    vector<int> colors(all + 1, INF), lastClass(all + 1, 0);
    colors[0] = 0;
    for (int s = 1; s <= all; s++) {
        int lowest = s & -s, others = s ^ lowest;
        for (int sub = others;; sub = (sub - 1) & others) {
            int cls = sub | lowest;
            if (independent[cls] && colors[s ^ cls] + 1 < colors[s]) {
                colors[s] = colors[s ^ cls] + 1;
                lastClass[s] = cls;
            }
            if (sub == 0) break;
        }
    }

    // Peel off the chosen colour classes to build the colouring.
    vector<int> colorOf(n);
    int current = 0;
    for (int s = all; s; s ^= lastClass[s]) {
        current++;
        for (int v = 0; v < n; v++)
            if (lastClass[s] >> v & 1) colorOf[v] = current;
    }
    cout << colors[all] << '\n';
    for (int v = 0; v < n; v++) cout << colorOf[v] << (v + 1 == n ? '\n' : ' ');
}
```
