## Approach

Segment `i` is the line `y = s·x + (y1 − s·x1)` with integer slope `s = (y2 − y1)/(x2 − x1)`, restricted to `x1 ≤ x ≤ x2`. Use a Li Chao tree over the positions `0..m`. A segment is inserted like a range update: it goes into each of the O(log m) nodes that exactly cover `[x1, x2]`. Inside such a node it is inserted the usual Li Chao way: the node keeps whichever line is higher at its midpoint, and the other line continues into the one child where it can still win. Then every line stored on the path from the root to leaf `x` covers `x`, so the answer is the maximum over that path, or `−1` if the path holds no line. All values are exact 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log² m + m log m)
- **Space Complexity:** O(m)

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

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;
    LiChaoTree tree(m + 1);
    for (int i = 0; i < n; i++) {
        long long x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;
        long long slope = (y2 - y1) / (x2 - x1);   // exact: the slope is an integer
        tree.insert(x1, x2, slope, y1 - slope * x1);
    }
    string out;
    for (int x = 0; x <= m; x++) {
        if (x) out += ' ';
        out += to_string(tree.query(x).value_or(-1));
    }
    out += '\n';
    cout << out;
}
```
