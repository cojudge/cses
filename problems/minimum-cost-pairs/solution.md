## Approach

After sorting, an optimal pairing matches neighbours. For an interval we keep four min-cost arrays indexed by pair count: unrestricted, first element unused, last element unused, and both unused; each is concave. Combining two adjacent intervals uses min-plus convolution of concave sequences (merge of their sorted marginal gains) for matchings not using the crossing pair, and the analogous convolution plus the crossing gap for matchings that do, taking pointwise minima. A divide-and-conquer merge over the sorted array computes the root's unrestricted array in O(n log n).

## Complexity Analysis

- **Time Complexity:** O(n log n) for the divide-and-conquer merges (each level costs O(n))
- **Space Complexity:** O(n log n) worst case for retained merge arrays, O(n) per level if freed promptly

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
const ll INF = (ll)4e18;
vector<ll> a;

// Min-plus convolution of concave sequences via merging their
// (nondecreasing) marginal gains.
vector<ll> convConcave(const vector<ll>& X, const vector<ll>& Y) {
    vector<ll> dx, dy;
    for (size_t i = 1; i < X.size(); ++i) dx.push_back(X[i] - X[i - 1]);
    for (size_t i = 1; i < Y.size(); ++i) dy.push_back(Y[i] - Y[i - 1]);
    vector<ll> out;
    out.reserve(dx.size() + dy.size() + 1);
    ll s = X[0] + Y[0];
    out.push_back(s);
    size_t i = 0, j = 0;
    while (i < dx.size() && j < dy.size()) {
        if (dx[i] <= dy[j]) s += dx[i++];
        else s += dy[j++];
        out.push_back(s);
    }
    while (i < dx.size()) out.push_back(s += dx[i++]);
    while (j < dy.size()) out.push_back(s += dy[j++]);
    return out;
}

vector<ll> shiftedConv(const vector<ll>& X, const vector<ll>& Y, ll gap) {
    vector<ll> c = convConcave(X, Y);
    vector<ll> out;
    out.reserve(c.size() + 1);
    out.push_back(INF);
    for (ll v : c) out.push_back(v + gap);
    return out;
}

vector<ll> pointwiseMin(const vector<ll>& U, const vector<ll>& V) {
    size_t len = max(U.size(), V.size());
    vector<ll> out(len);
    for (size_t i = 0; i < len; ++i) {
        ll u = i < U.size() ? U[i] : INF;
        ll v = i < V.size() ? V[i] : INF;
        out[i] = min(u, v);
    }
    return out;
}

// For an interval: four concave arrays indexed by pair count:
// [0]=free, [1]=first unused, [2]=last unused, [3]=both unused.
struct Seg {
    vector<ll> v[4];
    int len = 0;
};

Seg combineSeg(const Seg& A, const Seg& B, ll gap) {
    Seg res;
    res.len = A.len + B.len;
    res.v[0] = pointwiseMin(convConcave(A.v[0], B.v[0]), shiftedConv(A.v[2], B.v[1], gap));
    res.v[1] = pointwiseMin(convConcave(A.v[1], B.v[0]),
                            A.len >= 2 ? shiftedConv(A.v[3], B.v[1], gap) : vector<ll>{INF});
    res.v[2] = pointwiseMin(convConcave(A.v[0], B.v[2]),
                            B.len >= 2 ? shiftedConv(A.v[2], B.v[3], gap) : vector<ll>{INF});
    res.v[3] = pointwiseMin(convConcave(A.v[1], B.v[2]),
                            (A.len >= 2 && B.len >= 2) ? shiftedConv(A.v[3], B.v[3], gap) : vector<ll>{INF});
    return res;
}

Seg solveRec(int l, int r) {
    Seg seg;
    seg.len = r - l + 1;
    if (seg.len == 1) {
        for (int t = 0; t < 4; ++t) seg.v[t] = {0};
        return seg;
    }
    if (seg.len == 2) {
        seg.v[0] = {0, a[r] - a[l]};
        seg.v[1] = {0};
        seg.v[2] = {0};
        seg.v[3] = {0};
        return seg;
    }
    int mid = (l + r) / 2;
    Seg A = solveRec(l, mid);
    Seg B = solveRec(mid + 1, r);
    return combineSeg(A, B, a[mid + 1] - a[mid]);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    a.resize(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    sort(a.begin(), a.end());

    // Divide and conquer over the sorted array: each interval keeps
    // four concave min-cost arrays (with boundary exclusions), and
    // neighbours combine by marginal-merge convolution plus the
    // optional crossing pair. The root's free array is the answer.
    Seg root = solveRec(0, n - 1);
    for (int k = 1; k <= n / 2; ++k) {
        if (k > 1) cout << ' ';
        cout << root.v[0][k];
    }
    cout << '\n';
    return 0;
}
```
