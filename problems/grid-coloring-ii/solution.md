## Approach

Each cell chooses between its two allowed colors (all except the original), encoded by one boolean variable. For every pair of adjacent cells and every color both may use, forbid the combination where both take that color: a binary clause over the two variables. The resulting 2-SAT instance is solved with Kosaraju's strongly-connected-components algorithm on the implication graph (literal `2v`/`2v+1` for false/true, negation by xor with 1); unsatisfiability means the instance is impossible, and a satisfying assignment gives a valid recoloring.

## Complexity Analysis

- **Time Complexity:** O(nm) for building the implication graph and running the two SCC passes
- **Space Complexity:** O(nm)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<string> grid(n);
    for (int i = 0; i < n; ++i) cin >> grid[i];

    int cells = n * m;
    vector<array<int, 2>> allowed(cells);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            int id = i * m + j;
            int k = 0;
            for (int c = 0; c < 3; ++c) {
                if (c != grid[i][j] - 'A') allowed[id][k++] = c;
            }
        }
    }

    // 2-SAT: variable v (cell) is false -> allowed[v][0], true ->
    // allowed[v][1]. For adjacent cells and each common allowed
    // colour c, forbid both taking c. Literal encoding:
    // 2*v + bit, negation is xor 1.
    int nodes = 2 * cells;
    vector<vector<int>> adj(nodes), radj(nodes);
    auto addImp = [&](int a, int b) {
        adj[a].push_back(b);
        radj[b].push_back(a);
    };
    const int dirs[2][2] = {{1, 0}, {0, 1}};
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            int u = i * m + j;
            for (auto& d : dirs) {
                int ni = i + d[0], nj = j + d[1];
                if (ni >= n || nj >= m) continue;
                int v = ni * m + nj;
                for (int c = 0; c < 3; ++c) {
                    if (c == grid[i][j] - 'A' || c == grid[ni][nj] - 'A') continue;
                    int bu = (allowed[u][0] == c) ? 0 : 1;
                    int bv = (allowed[v][0] == c) ? 0 : 1;
                    int lu = 2 * u + bu;
                    int lv = 2 * v + bv;
                    addImp(lu, lv ^ 1);
                    addImp(lv, lu ^ 1);
                }
            }
        }
    }

    // Kosaraju, iterative: finish order on adj, components on radj.
    vector<char> visited(nodes, 0);
    vector<int> order;
    order.reserve(nodes);
    vector<int> stack;
    vector<int> itidx;
    for (int s = 0; s < nodes; ++s) {
        if (visited[s]) continue;
        stack.push_back(s);
        itidx.push_back(0);
        visited[s] = 1;
        while (!stack.empty()) {
            int node = stack.back();
            int& ii = itidx.back();
            if (ii < (int)adj[node].size()) {
                int nxt = adj[node][ii++];
                if (!visited[nxt]) {
                    visited[nxt] = 1;
                    stack.push_back(nxt);
                    itidx.push_back(0);
                }
            } else {
                order.push_back(node);
                stack.pop_back();
                itidx.pop_back();
            }
        }
    }
    vector<int> comp(nodes, -1);
    int compCnt = 0;
    vector<int> stack2;
    for (int oi = nodes - 1; oi >= 0; --oi) {
        int s = order[oi];
        if (comp[s] != -1) continue;
        stack2.clear();
        stack2.push_back(s);
        comp[s] = compCnt;
        while (!stack2.empty()) {
            int node = stack2.back();
            stack2.pop_back();
            for (int w : radj[node]) {
                if (comp[w] == -1) {
                    comp[w] = compCnt;
                    stack2.push_back(w);
                }
            }
        }
        ++compCnt;
    }

    vector<int> value(cells, 0);
    for (int v = 0; v < cells; ++v) {
        if (comp[2 * v] == comp[2 * v + 1]) {
            cout << "IMPOSSIBLE\n";
            return 0;
        }
        value[v] = comp[2 * v + 1] > comp[2 * v] ? 1 : 0;
    }
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            int id = i * m + j;
            cout << char('A' + allowed[id][value[id]]);
        }
        cout << '\n';
    }
    return 0;
}
```
