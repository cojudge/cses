## Approach

Root the tree and DP over the subtree: for each node, `dp[u][t]` is the maximum number of offices in its subtree given that the nearest selected office in the subtree is at distance `t` from `u` (with `t = d` as the sentinel for "at least `d` away, or none"). Selecting `u` gives state `0`; not selecting it starts from the sentinel state. Merging a child whose nearest selected office is at distance `c` from `u` is compatible exactly when the previous nearest distance `t` and `c` sum to at least `d` (or one of them is the sentinel), and the merged nearest distance is `min(t, c)`; suffix maxima over the child and current tables make each merge linear in `d`. Merge choices are stored per edge and state, so one optimal set is reconstructed top-down from the root's best state. If `d` exceeds the tree diameter (found with two farthest-node searches), a single office is optimal.

## Complexity Analysis

- **Time Complexity:** O(n · d), where `d` is capped by the tree diameter
- **Space Complexity:** O(n · d)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long dInput;
    if (!(cin >> n >> dInput)) return 0;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    if (n == 1) {
        cout << "1\n1\n";
        return 0;
    }

    // Root the tree at 1 (iterative preorder; reversed it is a valid
    // postorder). Also compute the diameter to handle d > diameter and
    // to cap the DP's distance states.
    vector<int> parent(n + 1, 0), depth(n + 1, 0), order;
    order.reserve(n);
    {
        vector<int> stack = {1};
        parent[1] = -1;
        while (!stack.empty()) {
            int u = stack.back();
            stack.pop_back();
            order.push_back(u);
            for (int v : adj[u]) {
                if (v != parent[u]) {
                    parent[v] = u;
                    depth[v] = depth[u] + 1;
                    stack.push_back(v);
                }
            }
        }
    }
    auto farthest = [&](int src) {
        vector<int> dist(n + 1, -1);
        vector<int> stack = {src};
        dist[src] = 0;
        int far = src;
        while (!stack.empty()) {
            int u = stack.back();
            stack.pop_back();
            if (dist[u] > dist[far]) far = u;
            for (int v : adj[u]) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    stack.push_back(v);
                }
            }
        }
        return pair<int, int>{far, dist[far]};
    };
    auto [endA, _] = farthest(1);
    auto [endB, diameter] = farthest(endA);
    (void)endB;
    if (dInput > diameter) {
        cout << "1\n1\n";
        return 0;
    }
    int D = (int)dInput;  // distance cap for DP states

    // dp[u][t] = maximum offices in u's subtree when the nearest
    // selected office in the subtree is at distance t from u
    // (t = D is the sentinel "at least D away, or none").
    const int NEG = -1000000000;
    int W = D + 1;
    vector<int> dp((size_t)(n + 1) * W, NEG);
    auto DP = [&](int u, int t) -> int& { return dp[(size_t)u * W + t]; };
    // choices[v][t] packs (prevState << 32 | childState) for the merge of
    // child v into its parent resulting in state t.
    vector<long long> choiceFlat((size_t)(n + 1) * W, -1);

    vector<int> Carr(W), sufC(W + 2), argC(W + 2), sufA(W + 2), argA(W + 2), newDP(W);
    vector<int> childStateForC(W);

    // Reversed preorder processes children before parents.
    for (int oi = n - 1; oi >= 0; oi--) {
        int u = order[oi];
        DP(u, 0) = 1;   // select u
        DP(u, D) = 0;   // do not select u (yet)
        for (int v : adj[u]) {
            if (v == parent[u]) continue;
            // Child distances from u: c = min(state_v + 1, D).
            fill(Carr.begin(), Carr.end(), NEG);
            childStateForC[D] = (DP(v, D) >= DP(v, D - 1) ? D : D - 1);
            if (D >= 1) Carr[D] = max(DP(v, D - 1), DP(v, D));
            for (int c = 1; c < D; c++) {
                Carr[c] = DP(v, c - 1);
                childStateForC[c] = c - 1;
            }
            // Suffix maxima over c and over current A (= dp[u] so far).
            sufC[D + 1] = NEG;
            argC[D + 1] = -1;
            for (int k = D; k >= 0; k--) {
                if (Carr[k] >= sufC[k + 1]) {
                    sufC[k] = Carr[k];
                    argC[k] = k;
                } else {
                    sufC[k] = sufC[k + 1];
                    argC[k] = argC[k + 1];
                }
            }
            sufA[D + 1] = NEG;
            argA[D + 1] = -1;
            for (int k = D; k >= 0; k--) {
                int aval = DP(u, k);
                if (aval >= sufA[k + 1]) {
                    sufA[k] = aval;
                    argA[k] = k;
                } else {
                    sufA[k] = sufA[k + 1];
                    argA[k] = argA[k + 1];
                }
            }
            fill(newDP.begin(), newDP.end(), NEG);
            for (int tp = 0; tp <= D; tp++) {
                int best = NEG;
                long long bestPacked = -1;
                // Candidate 1: previous state is exactly tp.
                {
                    int thresh = max(tp, D - tp);
                    if (thresh <= D && DP(u, tp) != NEG && sufC[thresh] != NEG) {
                        int val = DP(u, tp) + sufC[thresh];
                        if (val > best) {
                            best = val;
                            int cbest = argC[thresh];
                            int childState = (cbest < D) ? childStateForC[cbest] : childStateForC[D];
                            bestPacked = ((long long)tp << 32) | (unsigned int)childState;
                        }
                    }
                }
                // Candidate 2: child distance is exactly tp (tp >= 1),
                // previous state > tp.
                if (tp >= 1) {
                    int thresh = max(tp + 1, D - tp);
                    if (thresh <= D && Carr[tp] != NEG && sufA[thresh] != NEG) {
                        int val = Carr[tp] + sufA[thresh];
                        if (val > best) {
                            best = val;
                            int prevT = argA[thresh];
                            bestPacked = ((long long)prevT << 32) | (unsigned int)(tp - 1);
                        }
                    }
                }
                newDP[tp] = best;
                choiceFlat[(size_t)v * W + tp] = bestPacked;
            }
            for (int t = 0; t <= D; t++) DP(u, t) = newDP[t];
        }
    }

    int rootBestT = D;
    for (int t = 0; t <= D; t++) {
        if (DP(1, t) > DP(1, rootBestT)) rootBestT = t;
    }

    // Iterative reconstruction from the stored merge choices.
    vector<char> selected(n + 1, 0);
    vector<pair<int, int>> stack2;
    stack2.push_back({1, rootBestT});
    vector<int> childs;
    vector<int> chosenStates;
    while (!stack2.empty()) {
        auto [u, stateT] = stack2.back();
        stack2.pop_back();
        childs.clear();
        for (int v : adj[u]) {
            if (v != parent[u]) childs.push_back(v);
        }
        chosenStates.assign(childs.size(), -1);
        int curT = stateT;
        for (int i = (int)childs.size() - 1; i >= 0; i--) {
            int v = childs[i];
            long long packed = choiceFlat[(size_t)v * W + curT];
            int prevT = (int)(packed >> 32);
            int childState = (int)(packed & 0xffffffffLL);
            chosenStates[i] = childState;
            curT = prevT;
        }
        if (curT == 0) selected[u] = 1;
        for (size_t i = 0; i < childs.size(); i++) {
            stack2.push_back({childs[i], chosenStates[i]});
        }
    }

    vector<int> answer;
    for (int v = 1; v <= n; v++) {
        if (selected[v]) answer.push_back(v);
    }
    cout << answer.size() << '\n';
    for (size_t i = 0; i < answer.size(); i++) {
        if (i > 0) cout << ' ';
        cout << answer[i];
    }
    if (!answer.empty()) cout << '\n';
}
```
