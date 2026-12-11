#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long k;
    if (!(cin >> n >> k)) return 0;
    vector<int> x(n);
    for (int i = 0; i < n; ++i) cin >> x[i];

    // Order elements by increasing value, ties by initial position.
    vector<int> order(n);
    iota(order.begin(), order.end(), 0);
    sort(order.begin(), order.end(), [&](int a, int b) {
        if (x[a] != x[b]) return x[a] < x[b];
        return a < b;
    });

    // After k rounds an element can have moved left at most k
    // positions. Processing elements in increasing value order
    // and giving each the earliest still-free position at least
    // initialPos - k yields exactly the array bubble sort
    // reaches after k rounds.
    set<int> available;
    for (int i = 0; i < n; ++i) available.insert(i);
    vector<int> result(n);
    for (int idx : order) {
        long long lo = max(0LL, (long long)idx - k);
        auto it = available.lower_bound((int)lo);
        result[*it] = x[idx];
        available.erase(it);
    }

    for (int i = 0; i < n; ++i) {
        if (i) cout << ' ';
        cout << result[i];
    }
    cout << '\n';
    return 0;
}
