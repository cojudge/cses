## Approach

Model a state as the pair of amounts in the two containers. The six legal operations (fill, empty, pour either way) are edges whose weights are the amounts of water they transfer — all positive, so Dijkstra's algorithm on this graph yields, for every state, the minimum total amount of moved water reaching it. Any state with amount `x` in container A is a goal; taking the cheapest such state and following predecessor links back to `(0, 0)` gives an optimal move sequence, and unreachable goals (for instance when `x` is not a multiple of `gcd(a, b)`) mean the answer is `-1`.

## Complexity Analysis

- **Time Complexity:** O(a·b log(a·b)) for Dijkstra over the (a+1)(b+1) states
- **Space Complexity:** O(a·b) for distances and predecessor links

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int a, b, x;
    if (!(cin >> a >> b >> x)) return 0;
    if (x > a) {
        cout << -1 << '\n';
        return 0;
    }

    // States are (amount in A, amount in B). The six moves have
    // positive weights equal to the transferred water amount, so
    // Dijkstra's algorithm finds, for every state, the minimum
    // total amount of moved water. The goal is any state with
    // amount x in A.
    const int INF = 1e9;
    vector<vector<int>> dist(a + 1, vector<int>(b + 1, INF));
    vector<vector<array<int, 2>>> prev_state(a + 1, vector<array<int, 2>>(b + 1, {-1, -1}));
    vector<vector<string>> prev_move(a + 1, vector<string>(b + 1));

    using State = tuple<int, int, int>; // (distance, in A, in B)
    priority_queue<State, vector<State>, greater<State>> pq;
    dist[0][0] = 0;
    pq.push({0, 0, 0});

    auto relax = [&](int from_a, int from_b, int to_a, int to_b, int cost, const string& name) {
        int nd = dist[from_a][from_b] + cost;
        if (nd < dist[to_a][to_b]) {
            dist[to_a][to_b] = nd;
            prev_state[to_a][to_b] = {from_a, from_b};
            prev_move[to_a][to_b] = name;
            pq.push({nd, to_a, to_b});
        }
    };

    while (!pq.empty()) {
        auto [d, ca, cb] = pq.top();
        pq.pop();
        if (d != dist[ca][cb]) continue;
        if (ca < a) relax(ca, cb, a, cb, a - ca, "FILL A");
        if (cb < b) relax(ca, cb, ca, b, b - cb, "FILL B");
        if (ca > 0) relax(ca, cb, 0, cb, ca, "EMPTY A");
        if (cb > 0) relax(ca, cb, ca, 0, cb, "EMPTY B");
        int pour_ab = min(ca, b - cb);
        if (pour_ab > 0) relax(ca, cb, ca - pour_ab, cb + pour_ab, pour_ab, "MOVE A B");
        int pour_ba = min(cb, a - ca);
        if (pour_ba > 0) relax(ca, cb, ca + pour_ba, cb - pour_ba, pour_ba, "MOVE B A");
    }

    int best_b = -1;
    int best = INF;
    for (int cb = 0; cb <= b; ++cb) {
        if (dist[x][cb] < best) {
            best = dist[x][cb];
            best_b = cb;
        }
    }
    if (best_b == -1 || best == INF) {
        cout << -1 << '\n';
        return 0;
    }

    vector<string> moves;
    int ca = x, cb = best_b;
    while (!(ca == 0 && cb == 0)) {
        moves.push_back(prev_move[ca][cb]);
        auto prev = prev_state[ca][cb];
        ca = prev[0];
        cb = prev[1];
    }
    reverse(moves.begin(), moves.end());

    cout << moves.size() << ' ' << best << '\n';
    for (auto& move : moves) cout << move << '\n';
    return 0;
}
```
