#include <bits/stdc++.h>
using namespace std;

constexpr int MOD = 1'000'000'007;

int add_mod(int a, int b) {
    int s = a + b;
    if (s >= MOD) s -= MOD;
    return s;
}

// Fenwick tree for prefix sums modulo MOD.
struct Fenwick {
    int n;
    vector<int> bit;
    explicit Fenwick(int n_) : n(n_), bit(n_ + 1, 0) {}

    void add(int idx, int delta) {
        for (; idx <= n; idx += idx & -idx) bit[idx] = add_mod(bit[idx], delta);
    }

    int sum_prefix(int idx) const {
        int s = 0;
        for (; idx > 0; idx -= idx & -idx) s = add_mod(s, bit[idx]);
        return s;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> x(n);
    for (int i = 0; i < n; ++i) cin >> x[i];

    // Coordinate-compress the values to 1..m for the Fenwick tree.
    vector<int> values = x;
    sort(values.begin(), values.end());
    values.erase(unique(values.begin(), values.end()), values.end());
    int m = (int)values.size();

    Fenwick bit(m);
    int answer = 0;
    for (int v : x) {
        int c = (int)(lower_bound(values.begin(), values.end(), v) - values.begin()) + 1;
        // Subsequences ending with v: the singleton [v], plus every
        // increasing subsequence ending with a strictly smaller value
        // seen earlier (prefix sum up to c-1).
        int cur = add_mod(bit.sum_prefix(c - 1), 1);
        bit.add(c, cur);
        answer = add_mod(answer, cur);
    }
    cout << answer << '\n';
    return 0;
}
