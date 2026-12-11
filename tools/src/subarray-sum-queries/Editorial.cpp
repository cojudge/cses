#include <bits/stdc++.h>
using namespace std;

// Everything is clamped at 0 because the empty subarray is allowed.
struct Node {
    long long sum = 0, prefix = 0, suffix = 0, best = 0;
};

Node makeLeaf(long long value) {
    long long positive = max(0LL, value);
    return {value, positive, positive, positive};
}

Node combine(const Node &l, const Node &r) {
    Node res;
    res.sum = l.sum + r.sum;
    res.prefix = max(l.prefix, l.sum + r.prefix);
    res.suffix = max(r.suffix, r.sum + l.suffix);
    res.best = max({l.best, r.best, l.suffix + r.prefix});  // or a subarray crossing the middle
    return res;
}

int n;
vector<Node> tree;

void update(int node, int lo, int hi, int pos, long long value) {
    if (lo == hi) { tree[node] = makeLeaf(value); return; }
    int mid = (lo + hi) / 2;
    if (pos <= mid) update(2 * node, lo, mid, pos, value);
    else update(2 * node + 1, mid + 1, hi, pos, value);
    tree[node] = combine(tree[2 * node], tree[2 * node + 1]);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int m;
    cin >> n >> m;
    tree.assign(4 * n, Node());
    for (int i = 1; i <= n; i++) {
        long long v;
        cin >> v;
        update(1, 1, n, i, v);
    }
    while (m--) {
        int k;
        long long x;
        cin >> k >> x;
        update(1, 1, n, k, x);
        cout << tree[1].best << '\n';
    }
}
