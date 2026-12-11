## Approach

A city lies on every route from `1` to `n` exactly when it dominates `n` in the flow graph rooted at `1` and postdominates `1`, i.e. dominates `1` in the reversed graph rooted at `n`. Immediate dominators for both flow graphs are computed with the Lengauer-Tarjan algorithm: a DFS numbering, semi-dominator computation in decreasing DFS order with a link/eval disjoint-set structure, bucket processing, and a final correction pass (in increasing DFS order). The critical cities are the intersection of the ancestor chain of `n` in the forward dominator tree with the ancestor chain of `1` in the reversed dominator tree; vertices unreachable from the respective roots are ignored, so only vertices on some `1`-to-`n` route can qualify.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Immediate dominators (Lengauer-Tarjan) for the flow graph rooted at
// `root`, considering only vertices reachable from it. Returns idom by
// original vertex id (idom[root] = root, 0 for unreachable vertices).
vector<int> dominators(const vector<vector<int>>& g, const vector<vector<int>>& rg, int n, int root) {
    // Iterative DFS numbering.
    vector<int> dfsNum(n + 1, 0), vertex(n + 1, 0), parent(n + 1, 0);
    int timer = 0;
    struct Frame {
        int u;
        size_t idx;
    };
    vector<Frame> stack;
    timer = 1;
    dfsNum[root] = 1;
    vertex[1] = root;
    parent[1] = 0;
    stack.push_back({root, 0});
    while (!stack.empty()) {
        Frame& fr = stack.back();
        int u = fr.u;
        if (fr.idx < g[u].size()) {
            int v = g[u][fr.idx++];
            if (dfsNum[v] == 0) {
                ++timer;
                dfsNum[v] = timer;
                vertex[timer] = v;
                parent[timer] = dfsNum[u];
                stack.push_back({v, 0});
            }
        } else {
            stack.pop_back();
        }
    }
    int R = timer;

    vector<int> semi(R + 1), idom(R + 1, 0), dsu(R + 1), label(R + 1);
    for (int i = 1; i <= R; i++) {
        semi[i] = i;
        dsu[i] = i;
        label[i] = i;
    }
    vector<vector<int>> bucket(R + 1);
    vector<int> path;
    path.reserve(R);

    auto evalNode = [&](int x) {
        if (dsu[x] == x) return label[x];
        path.clear();
        int cur = x;
        while (dsu[cur] != cur) {
            path.push_back(cur);
            cur = dsu[cur];
        }
        int rootd = cur;
        int best = label[rootd];
        for (int pi = (int)path.size() - 1; pi >= 0; pi--) {
            int node = path[pi];
            if (semi[label[node]] < semi[best]) best = label[node];
            label[node] = best;
            dsu[node] = rootd;
        }
        return best;
    };

    for (int i = R; i >= 2; i--) {
        int w = vertex[i];
        for (int pnode : rg[w]) {
            int pn = dfsNum[pnode];
            if (pn == 0) continue;
            int u = evalNode(pn);
            if (semi[u] < semi[i]) semi[i] = semi[u];
        }
        bucket[semi[i]].push_back(i);
        dsu[i] = parent[i];  // link(parent[i], i)
        int p = parent[i];
        while (!bucket[p].empty()) {
            int v = bucket[p].back();
            bucket[p].pop_back();
            int u = evalNode(v);
            idom[v] = (semi[u] < semi[v]) ? u : p;
        }
    }
    idom[1] = 1;
    for (int i = 2; i <= R; i++) {
        if (idom[i] != semi[i]) idom[i] = idom[idom[i]];
    }

    vector<int> idomByNode(n + 1, 0);
    for (int i = 1; i <= R; i++) idomByNode[vertex[i]] = vertex[idom[i]];
    return idomByNode;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<int>> adj(n + 1), radj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        radj[b].push_back(a);
    }

    // A vertex is critical iff it dominates n from 1 (forward dominators)
    // and postdominates 1 (dominators of 1 in the reversed graph from n).
    vector<int> idomF = dominators(adj, radj, n, 1);
    vector<int> idomR = dominators(radj, adj, n, n);

    vector<char> inF(n + 1, 0), inR(n + 1, 0);
    for (int cur = n; cur != 0;) {
        inF[cur] = 1;
        if (cur == 1) break;
        cur = idomF[cur];
    }
    for (int cur = 1; cur != 0;) {
        inR[cur] = 1;
        if (cur == n) break;
        cur = idomR[cur];
    }
    vector<int> answer;
    for (int v = 1; v <= n; v++) {
        if (inF[v] && inR[v]) answer.push_back(v);
    }
    cout << answer.size() << '\n';
    for (size_t i = 0; i < answer.size(); i++) {
        if (i > 0) cout << ' ';
        cout << answer[i];
    }
    if (!answer.empty()) cout << '\n';
}
```
