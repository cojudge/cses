#include <bits/stdc++.h>
using namespace std;

struct Fenwick {
    int n;
    vector<int> bit;
    explicit Fenwick(int n_) : n(n_), bit(n_ + 1, 0) {}
    void add(int idx, int delta) {
        for (int i = idx + 1; i <= n; i += i & -i) bit[i] += delta;
    }
    int sum_up_to(int idx) const {
        int s = 0;
        for (int i = idx + 1; i > 0; i -= i & -i) s += bit[i];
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

    vector<int> sorted = x;
    sort(sorted.begin(), sorted.end());
    sorted.erase(unique(sorted.begin(), sorted.end()), sorted.end());

    // In one round an element moves left at most once, and it must
    // cross every greater element initially before it. The number
    // of rounds is the maximum, over all elements, of that count
    // of greater predecessors.
    Fenwick bit((int)sorted.size());
    int answer = 0;
    for (int i = 0; i < n; ++i) {
        int r = lower_bound(sorted.begin(), sorted.end(), x[i]) - sorted.begin();
        int not_greater_before = bit.sum_up_to(r);
        int greater_before = i - not_greater_before;
        answer = max(answer, greater_before);
        bit.add(r, 1);
    }
    cout << answer << '\n';
    return 0;
}
