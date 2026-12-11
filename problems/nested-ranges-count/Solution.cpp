#include <bits/stdc++.h>
using namespace std;

// Fenwick tree for prefix counts.
struct Fenwick {
    vector<int> tree;
    explicit Fenwick(int n) : tree(n + 1, 0) {}
    void add(int i) { for (; i < (int)tree.size(); i += i & -i) tree[i]++; }
    int prefix(int i) const { int s = 0; for (; i > 0; i -= i & -i) s += tree[i]; return s; }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> x(n), y(n);
    for (int i = 0; i < n; i++) cin >> x[i] >> y[i];

    // Compress the end points to 1..m.
    vector<int> ends(y);
    sort(ends.begin(), ends.end());
    ends.erase(unique(ends.begin(), ends.end()), ends.end());
    int m = ends.size();
    vector<int> rank(n);
    for (int i = 0; i < n; i++) rank[i] = lower_bound(ends.begin(), ends.end(), y[i]) - ends.begin() + 1;

    // Start ascending; equal starts: end descending.
    vector<int> order(n);
    iota(order.begin(), order.end(), 0);
    sort(order.begin(), order.end(), [&](int a, int b) {
        return x[a] != x[b] ? x[a] < x[b] : y[a] > y[b];
    });

    vector<long long> contains(n), containedIn(n);

    // Scan from the right: later ranges have start >= ours; count those with end <= ours.
    Fenwick right(m);
    for (int t = n - 1; t >= 0; t--) {
        int i = order[t];
        contains[i] = right.prefix(rank[i]);
        right.add(rank[i]);
    }

    // Scan from the left: earlier ranges have start <= ours; count those with end >= ours.
    Fenwick left(m);
    for (int t = 0; t < n; t++) {
        int i = order[t];
        containedIn[i] = t - left.prefix(rank[i] - 1);
        left.add(rank[i]);
    }

    for (int i = 0; i < n; i++) cout << contains[i] << (i + 1 < n ? ' ' : '\n');
    for (int i = 0; i < n; i++) cout << containedIn[i] << (i + 1 < n ? ' ' : '\n');
    return 0;
}
