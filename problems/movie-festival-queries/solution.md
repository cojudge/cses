## Approach

For a single query the classic greedy is optimal: from the current time, watch the movie that ends earliest among those starting no earlier than now, and repeat. Precompute `finishAt[t]`, the earliest end time of a movie starting at time `≥ t`, with a suffix minimum over all time points. One greedy step moves from time `t` to `finishAt[t]`. After the first movie we are always at some end time, so build binary lifting tables over the distinct end times: `jump[j][v]` is where `2^j` further steps lead. A query takes the first step from `a`, then takes the largest jumps that stay `≤ b`, counting the movies.

## Complexity Analysis

- **Time Complexity:** O(T + (n + q) log n), with T = 10^6 time points
- **Space Complexity:** O(T + n log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int MAXT = 1000000;
    const int NONE = MAXT + 1;  // "no movie can be watched any more"
    int n, q;
    cin >> n >> q;

    // finishAt[t] = earliest end time of a movie that starts at time >= t (greedy step from t).
    vector<int> finishAt(MAXT + 2, NONE);
    for (int i = 0; i < n; i++) {
        int s, e;
        cin >> s >> e;
        finishAt[s] = min(finishAt[s], e);
    }
    for (int t = MAXT - 1; t >= 1; t--) finishAt[t] = min(finishAt[t], finishAt[t + 1]);

    // Only end times can be reached after a step, so lift over the distinct end times.
    vector<int> times;  // compressed end times, plus NONE
    for (int t = 1; t <= MAXT; t++)
        if (finishAt[t] != NONE) times.push_back(finishAt[t]);
    times.push_back(NONE);
    sort(times.begin(), times.end());
    times.erase(unique(times.begin(), times.end()), times.end());
    int m = times.size();
    auto id = [&](int t) { return int(lower_bound(times.begin(), times.end(), t) - times.begin()); };

    const int LOG = 18;
    // jump[j][v]: the time reached from end time times[v] after 2^j more greedy movies
    vector<vector<int>> jump(LOG, vector<int>(m));
    for (int v = 0; v < m; v++) jump[0][v] = times[v] == NONE ? v : id(finishAt[times[v]]);
    for (int j = 1; j < LOG; j++)
        for (int v = 0; v < m; v++) jump[j][v] = jump[j - 1][jump[j - 1][v]];

    while (q--) {
        int a, b;
        cin >> a >> b;
        int first = finishAt[a];  // the first greedy movie
        if (first > b) {
            cout << 0 << '\n';
            continue;
        }
        int v = id(first), watched = 1;
        for (int j = LOG - 1; j >= 0; j--)
            if (times[jump[j][v]] <= b) {
                v = jump[j][v];
                watched += 1 << j;
            }
        cout << watched << '\n';
    }
}
```
