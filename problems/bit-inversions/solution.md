## Approach

Maintain the bit string in a segment tree where each node stores, separately for runs of `0`s and runs of `1`s, the longest prefix run, suffix run and internal run within its segment. Merging two children extends a prefix or suffix run only when the child's whole side is one run of that colour, and the best run either lies in a child or crosses the boundary as suffix plus prefix. A lazy flip flag swaps the `0` and `1` statistics of a node, so flipping one bit is a point update in O(log n) and the root's best values give the longest equal-bit substring after each update.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n) to build the tree and process each flip
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Node {
    int pref[2] = {0, 0};
    int suff[2] = {0, 0};
    int best[2] = {0, 0};
};

int n;
vector<Node> seg;
vector<char> lazy;

void apply_flip(int v) {
    swap(seg[v].pref[0], seg[v].pref[1]);
    swap(seg[v].suff[0], seg[v].suff[1]);
    swap(seg[v].best[0], seg[v].best[1]);
    lazy[v] ^= 1;
}

void push(int v) {
    if (lazy[v]) {
        apply_flip(v << 1);
        apply_flip(v << 1 | 1);
        lazy[v] = 0;
    }
}

Node merge_node(const Node& L, const Node& R, int left_len, int right_len) {
    Node res;
    for (int c = 0; c < 2; ++c) {
        res.pref[c] = (L.pref[c] == left_len) ? left_len + R.pref[c] : L.pref[c];
        res.suff[c] = (R.suff[c] == right_len) ? right_len + L.suff[c] : R.suff[c];
        res.best[c] = max({L.best[c], R.best[c], L.suff[c] + R.pref[c]});
    }
    return res;
}

void build(int v, int l, int r, const string& s) {
    if (l == r) {
        int b = s[l] - '0';
        seg[v].pref[b] = seg[v].suff[b] = seg[v].best[b] = 1;
        return;
    }
    int mid = (l + r) / 2;
    build(v << 1, l, mid, s);
    build(v << 1 | 1, mid + 1, r, s);
    seg[v] = merge_node(seg[v << 1], seg[v << 1 | 1], mid - l + 1, r - mid);
}

void update(int v, int l, int r, int pos) {
    if (l == r) {
        apply_flip(v);
        lazy[v] = 0;
        return;
    }
    push(v);
    int mid = (l + r) / 2;
    if (pos <= mid) update(v << 1, l, mid, pos);
    else update(v << 1 | 1, mid + 1, r, pos);
    seg[v] = merge_node(seg[v << 1], seg[v << 1 | 1], mid - l + 1, r - mid);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s;
    if (!(cin >> s)) return 0;
    n = (int)s.size();
    seg.assign(4 * max(1, n) + 5, Node());
    lazy.assign(4 * max(1, n) + 5, 0);
    if (n > 0) build(1, 0, n - 1, s);

    int m;
    cin >> m;
    for (int i = 0; i < m; ++i) {
        int x;
        cin >> x;
        update(1, 0, n - 1, x - 1);
        int ans = max(seg[1].best[0], seg[1].best[1]);
        cout << ans << (i + 1 == m ? '\n' : ' ');
    }
    return 0;
}
```
