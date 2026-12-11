## Approach

Choosing edges so that every vertex has even degree is exactly choosing a vector in the cycle space of the graph over GF(2): edge subsets whose incidence sums vanish at every vertex. The cycle space has dimension `m - n + c`, where `c` is the number of connected components (isolated vertices count as components and contribute nothing), so the number of Eulerian subgraphs is `2^(m - n + c)`. A disjoint-set union finds the components, and the power of two is evaluated modulo `1000000007` by binary exponentiation.

## Complexity Analysis

- **Time Complexity:** O((n + m) α(n))
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct DSU {
    vector<int> parent, sz;
    explicit DSU(int n) : parent(n + 1), sz(n + 1, 1) {
        iota(parent.begin(), parent.end(), 0);
    }
    int find(int x) {
        int root = x;
        while (parent[root] != root) root = parent[root];
        while (parent[x] != x) {
            int nxt = parent[x];
            parent[x] = root;
            x = nxt;
        }
        return root;
    }
    void unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return;
        if (sz[a] < sz[b]) swap(a, b);
        parent[b] = a;
        sz[a] += sz[b];
    }
};

long long modPow(long long base, long long e, long long mod) {
    long long r = 1;
    while (e > 0) {
        if (e & 1) r = r * base % mod;
        base = base * base % mod;
        e >>= 1;
    }
    return r;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    DSU dsu(n);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        dsu.unite(a, b);
    }
    long long components = 0;
    for (int i = 1; i <= n; i++) {
        if (dsu.find(i) == i) components++;
    }

    // Eulerian subgraphs (edge subsets with all even degrees) are exactly
    // the cycle space of the graph, whose dimension over GF(2) is
    // m - n + components. Hence the count is 2 to that power.
    long long exponent = (long long)m - n + components;
    cout << modPow(2, exponent, 1000000007LL) << '\n';
}
```
