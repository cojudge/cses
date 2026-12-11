## Approach

Split the absolute value: for a pizzeria `a ≤ k` the price is `(p[a] − a) + k`, and for `a ≥ k` it is `(p[a] + a) − k`. So keep the minimum of `p[a] − a` and of `p[a] + a` in segment trees. A query takes the prefix minimum over `[1, k]` of the first key and the suffix minimum over `[k, n]` of the second, adds `k` and subtracts `k` respectively, and prints the smaller one. A price change is a point update in both trees. Considering only one side of `k` is a common mistake.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const long long INF = LLONG_MAX / 4;

// Segment tree keeping, for every node, min(p[a] - a) and min(p[a] + a) over its range.
int n;
vector<long long> leftKey, rightKey;

void update(int node, int lo, int hi, int pos, long long price) {
    if (lo == hi) {
        leftKey[node] = price - pos;   // used when the pizzeria is left of us
        rightKey[node] = price + pos;  // used when the pizzeria is right of us
        return;
    }
    int mid = (lo + hi) / 2;
    if (pos <= mid) update(2 * node, lo, mid, pos, price);
    else update(2 * node + 1, mid + 1, hi, pos, price);
    leftKey[node] = min(leftKey[2 * node], leftKey[2 * node + 1]);
    rightKey[node] = min(rightKey[2 * node], rightKey[2 * node + 1]);
}

long long rangeMin(const vector<long long> &key, int node, int lo, int hi, int from, int to) {
    if (to < lo || hi < from) return INF;
    if (from <= lo && hi <= to) return key[node];
    int mid = (lo + hi) / 2;
    return min(rangeMin(key, 2 * node, lo, mid, from, to), rangeMin(key, 2 * node + 1, mid + 1, hi, from, to));
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> n >> q;
    leftKey.assign(4 * n, INF);
    rightKey.assign(4 * n, INF);
    for (int i = 1; i <= n; i++) {
        long long p;
        cin >> p;
        update(1, 1, n, i, p);
    }
    while (q--) {
        int type, k;
        cin >> type >> k;
        if (type == 1) {
            long long x;
            cin >> x;
            update(1, 1, n, k, x);
        } else {
            // a <= k: p[a] + (k - a);  a >= k: p[a] + (a - k)
            long long fromLeft = rangeMin(leftKey, 1, 1, n, 1, k) + k;
            long long fromRight = rangeMin(rightKey, 1, 1, n, k, n) - k;
            cout << min(fromLeft, fromRight) << '\n';
        }
    }
}
```
