## Approach

Count every value at its first occurrence inside the range: position `i` contributes to the query `[a, b]` exactly when `a ≤ i ≤ b` and the previous occurrence of `x[i]` lies before `a` (`prev[i] < a`). This is a two-dimensional count that can be done offline. Sort the queries by `a` and the positions by `prev[i]`. While sweeping `a` upwards, mark every position with `prev[i] < a` in a Fenwick tree over positions. The answer is the number of marked positions in `[a, b]`. (Sorting by `b` and keeping only the last occurrence of every value marked works equally well.)

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n + q)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> x(n + 1);
    for (int i = 1; i <= n; i++) cin >> x[i];

    // prev[i] = previous position with the same value (0 if none).
    // A value is counted once in [a, b]: at its first occurrence i, i.e. where prev[i] < a.
    vector<int> prev(n + 1);
    map<int, int> lastSeen;
    for (int i = 1; i <= n; i++) {
        auto it = lastSeen.find(x[i]);
        prev[i] = it == lastSeen.end() ? 0 : it->second;
        lastSeen[x[i]] = i;
    }

    // Offline by a: positions with prev[i] < a are "active"; count active positions in [a, b].
    vector<int> byPrev(n);  // positions sorted by prev
    iota(byPrev.begin(), byPrev.end(), 1);
    sort(byPrev.begin(), byPrev.end(), [&](int i, int j) { return prev[i] < prev[j]; });
    vector<array<int, 3>> queries(q);  // (a, b, index)
    for (int i = 0; i < q; i++) {
        cin >> queries[i][0] >> queries[i][1];
        queries[i][2] = i;
    }
    sort(queries.begin(), queries.end());

    vector<int> fenwick(n + 1, 0);
    auto activate = [&](int pos) { for (; pos <= n; pos += pos & -pos) fenwick[pos]++; };
    auto prefix = [&](int pos) {
        int s = 0;
        for (; pos > 0; pos -= pos & -pos) s += fenwick[pos];
        return s;
    };

    vector<int> answer(q);
    size_t next = 0;
    for (auto [a, b, id] : queries) {
        while (next < byPrev.size() && prev[byPrev[next]] < a) activate(byPrev[next++]);
        answer[id] = prefix(b) - prefix(a - 1);
    }
    for (int v : answer) cout << v << '\n';
}
```
