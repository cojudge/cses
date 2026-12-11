## Approach

Build a Li Chao tree over the integer positions `0..10^5`. A line active on `[l, r]` is inserted like a segment-tree range update. It is placed into each of the O(log X) nodes whose ranges exactly tile `[l, r]`, and inside each of them it is inserted the usual Li Chao way: keep the winner at the midpoint and push the loser into the one child where it may still win. Every line found on the path from the root to leaf `x` is therefore active at `x`, and the best active line at `x` is somewhere on that path. A query takes the maximum along the path. If no node on the path holds a line, no line is active and the answer is `NO`. Use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(log² X) per insertion and O(log X) per query, with X = 10^5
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
            int l, r;
            cin >> a >> b >> l >> r;
            tree.insert(l, r, a, b);       // active only on [l, r]
        } else {
            int x;
            cin >> x;
            auto best = tree.query(x);
            out += best ? to_string(*best) + '\n' : string("NO\n");
        }
    }
    cout << out;
}
```
