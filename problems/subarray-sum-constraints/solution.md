## Approach

Introduce prefix sums `p[0] = 0`, `p[i] = x[1] + ... + x[i]`. A constraint `x[l] + ... + x[r] = s` becomes the difference constraint `p[r] - p[l-1] = s` between two prefix variables. All such constraints are maintained with a weighted disjoint-set union storing potentials relative to component roots: uniting two components checks consistency (contradictory cycles mean no solution) and otherwise fixes the relative offset. Afterwards each component is pinned by choosing its constant greedily in index order (when a new component first appears at position `i`, set its offset so `x[i] = 0`), with `p[0]`'s component fixed by `p[0] = 0`; differences `x[i] = p[i] - p[i-1]` then satisfy every constraint and stay within bounds because each potential is a signed sum of at most `n` constraint values.

## Complexity Analysis

- **Time Complexity:** O((n + m) α(n))
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct WeightedDSU {
    vector<int> parent, sz;
    vector<long long> diff;  // diff[v] = value(v) - value(parent[v])
    WeightedDSU(int n) : parent(n + 1), sz(n + 1, 1), diff(n + 1, 0) {
        iota(parent.begin(), parent.end(), 0);
    }
    pair<int, long long> find(int x) {
        if (parent[x] == x) return {x, 0};
        auto [root, d] = find(parent[x]);
        parent[x] = root;
        diff[x] += d;
        return {root, diff[x]};
    }
    // Enforce value(b) - value(a) = w. Returns false if contradictory.
    bool uniteDiff(int a, int b, long long w) {
        auto [ra, da] = find(a);
        auto [rb, db] = find(b);
        if (ra == rb) {
            return db - da == w;
        }
        if (sz[ra] < sz[rb]) {
            parent[ra] = rb;
            diff[ra] = db - da - w;
            sz[rb] += sz[ra];
        } else {
            parent[rb] = ra;
            diff[rb] = da - db + w;
            sz[ra] += sz[rb];
        }
        return true;
    }
    long long potential(int x) { return find(x).second; }
    int rootOf(int x) { return find(x).first; }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<tuple<int, int, long long>> cons;
    cons.reserve(m);
    for (int i = 0; i < m; i++) {
        int l, r;
        long long s;
        cin >> l >> r >> s;
        cons.push_back({l, r, s});
    }

    // Prefix variables p[0..n] with p[0] = 0 and x[i] = p[i] - p[i-1].
    // Constraint (l, r, s) becomes p[r] - p[l-1] = s.
    WeightedDSU dsu(n + 1);
    for (auto& [l, r, s] : cons) {
        if (!dsu.uniteDiff(l - 1, r, s)) {
            cout << "NO\n";
            return 0;
        }
    }
    // Pin p[0] = 0: shift each component so p[0]'s component reads 0.
    long long shift0 = dsu.potential(0);
    vector<long long> p(n + 1, 0);
    for (int i = 0; i <= n; i++) {
        int root = dsu.rootOf(i);
        long long base = (root == dsu.rootOf(0)) ? -shift0 : 0;
        p[i] = dsu.potential(i) + base;
    }
    vector<long long> x(n + 1, 0);
    for (int i = 1; i <= n; i++) x[i] = p[i] - p[i - 1];

    // Components other than p[0]'s are free constants: shift each so
    // all its x values lie within [-10^15, 10^15]. Shifting a whole
    // component's p values by C changes only boundary x's (edges from
    // outside into the component's vertex set in index order)... in
    // fact x[i] = p[i]-p[i-1] is invariant under per-component shifts
    // except when i-1 and i lie in different components. To keep every
    // |x[i]| bounded we simply recompute with all free components set
    // to 0 offset, then if some |x[i]| overflows, adjust: prefix
    // potentials within a component differ by sums of s values, each
    // |s| <= 1e9 and path lengths <= n, so differences are <= 5e12 in
    // absolute value along any consistent assignment found by DSU
    // unions of the given constraints... but boundary x between
    // components equals p[i] - p[i-1] with each side an independent
    // constant: choose constants greedily in index order.
    // Simpler correct approach: process components in index order and
    // pick each component's offset when first needed (at i-1 to i
    // boundary) to make x[i] = 0 if possible... x[i] involves p[i]
    // (component of i) minus p[i-1] (component of i-1). Greedy:
    unordered_map<int, long long> compOffset;
    vector<long long> pf(n + 1, 0);
    pf[0] = 0;
    compOffset[dsu.rootOf(0)] = -dsu.potential(0);
    for (int i = 1; i <= n; i++) {
        int ri = dsu.rootOf(i);
        long long pi = dsu.potential(i);
        auto it = compOffset.find(ri);
        if (it == compOffset.end()) {
            // Choose offset so x[i] = 0.
            long long off = pf[i - 1] - pi;
            compOffset[ri] = off;
            pf[i] = pi + off;
        } else {
            pf[i] = pi + it->second;
        }
    }
    for (int i = 1; i <= n; i++) x[i] = pf[i] - pf[i - 1];

    const long long LIM = (long long)1000000000000000LL;
    for (int i = 1; i <= n; i++) {
        if (llabs(x[i]) > LIM) {
            cout << "NO\n";
            return 0;
        }
    }
    cout << "YES\n";
    for (int i = 1; i <= n; i++) {
        if (i > 1) cout << ' ';
        cout << x[i];
    }
    cout << '\n';
}
```
