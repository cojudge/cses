## Approach

All query points are integers in `[0, 10^5]`, so use a Li Chao tree over that range. Every node stores at most one line. To insert a new line into a node, compare it with the stored line at the node's midpoint and keep the winner there. Two lines cross at most once, so the loser can only be better on one side of the midpoint (the side where it wins at the endpoint); continue inserting it into that child only. A query for `x` follows the path from the root to leaf `x` and takes the maximum of the stored lines there. That path holds the best line for `x`, because a line was only ever pushed away from a node on the side where it loses. Values reach `10^9·10^5 + 10^9`, which fits in 64 bits.

## Complexity Analysis

- **Time Complexity:** O(n log X), with X = 10^5
- **Space Complexity:** O(X)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Li Chao tree (maximum) over integer positions [0, size). A node may hold one line;
// a query takes the best value over the nodes on the root-to-leaf path.
struct LiChaoTree {
    struct Line {
        long long slope, intercept;
        long long at(long long x) const { return slope * x + intercept; }
    };
    int size;
    vector<Line> lines;
    vector<char> used;

    explicit LiChaoTree(int n) : size(n), lines(4 * n), used(4 * n, 0) {}

    // Insert a line into the subtree of `node` covering [lo, hi].
    void insertWhole(int node, int lo, int hi, Line line) {
        while (true) {
            if (!used[node]) { used[node] = 1; lines[node] = line; return; }
            int mid = (lo + hi) / 2;
            bool betterLeft = line.at(lo) > lines[node].at(lo);
            bool betterMid = line.at(mid) > lines[node].at(mid);
            if (betterMid) swap(line, lines[node]);  // the node keeps the winner at mid
            if (lo == hi) return;
            if (betterLeft != betterMid) { node = 2 * node; hi = mid; }        // loser may win on the left
            else { node = 2 * node + 1; lo = mid + 1; }                         // ... or on the right
        }
    }

    // Insert a line that only exists on [l, r].
    void insertRange(int node, int lo, int hi, int l, int r, Line line) {
        if (r < lo || hi < l) return;
        if (l <= lo && hi <= r) { insertWhole(node, lo, hi, line); return; }
        int mid = (lo + hi) / 2;
        insertRange(2 * node, lo, mid, l, r, line);
        insertRange(2 * node + 1, mid + 1, hi, l, r, line);
    }
    void insert(int l, int r, long long slope, long long intercept) {
        insertRange(1, 0, size - 1, l, r, {slope, intercept});
    }

    // Maximum at x, or nullopt if no line covers x.
    optional<long long> query(int x) const {
        optional<long long> best;
        int node = 1, lo = 0, hi = size - 1;
        while (true) {
            if (used[node]) best = max(best.value_or(LLONG_MIN), lines[node].at(x));
            if (lo == hi) return best;
            int mid = (lo + hi) / 2;
            if (x <= mid) { node = 2 * node; hi = mid; }
            else { node = 2 * node + 1; lo = mid + 1; }
        }
    }
};

const int MAX_X = 100000;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    LiChaoTree tree(MAX_X + 1);
    string out;
    for (int i = 0; i < n; i++) {
        int type;
        cin >> type;
        if (type == 1) {
            long long a, b;
            cin >> a >> b;
            tree.insert(0, MAX_X, a, b);   // the line exists everywhere
        } else {
            int x;
            cin >> x;
            out += to_string(*tree.query(x)) + '\n';  // the first query adds a line
        }
    }
    cout << out;
}
```
