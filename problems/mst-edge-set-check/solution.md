## Approach

Fix one MST `T0` (Kruskal). A set `S` can lie in some MST only if it is acyclic. For each non-tree edge `e` in `S`, including it forces dropping a distinct tree edge of the same weight from the fundamental cycle of `e` in `T0`, and tree edges belonging to `S` may not be dropped. So the non-tree edges of `S` must be matched injectively to droppable tree edges (same weight, on their tree paths, not in `S`) — a bipartite matching problem per set, solved with augmenting paths. Tree paths and their maximum edges are handled with binary lifting over `T0`, acyclicity of each set with a rollback DSU (union, test, undo), and tree edges of the current set are marked with timestamps so matching adjacency lists only contain droppable edges.

## Complexity Analysis

- **Time Complexity:** O(m log m) preprocessing, plus per set O(|S| α(n)) for acyclicity and matching over the fundamental cycles
- **Space Complexity:** O(n log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct RollbackDSU {
    struct Change {
        int child, parentRoot, sizeBefore;
    };
    vector<int> parent, sz;
    vector<Change> hist;
    explicit RollbackDSU(int n) : parent(n + 1), sz(n + 1, 1) {
        iota(parent.begin(), parent.end(), 0);
    }
    int find(int x) const {
        while (parent[x] != x) x = parent[x];
        return x;
    }
    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) swap(a, b);
        hist.push_back({b, a, sz[a]});
        parent[b] = a;
        sz[a] += sz[b];
        return true;
    }
    int checkpoint() const { return (int)hist.size(); }
    void rollback(int target) {
        while ((int)hist.size() > target) {
            Change c = hist.back();
            hist.pop_back();
            parent[c.child] = c.child;
            sz[c.parentRoot] = c.sizeBefore;
        }
    }
};

struct DSU {
    vector<int> parent, sz;
    explicit DSU(int n) : parent(n + 1), sz(n + 1, 1) {
        iota(parent.begin(), parent.end(), 0);
    }
    int find(int x) {
        int root = x;
        while (parent[root] != root) root = parent[root];
        while (parent[x] != x) {
            int nxt = parent[x];
            parent[x] = root;
            x = nxt;
        }
        return root;
    }
    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) swap(a, b);
        parent[b] = a;
        sz[a] += sz[b];
        return true;
    }
};

const int LOG = 19;
int n, m, q;
vector<int> eu, ev, ew;
vector<vector<tuple<int, int, int>>> treeAdj;  // (to, weight, edge id)
vector<vector<int>> upTable;
vector<int> depthArr, parentNode, edgeWeightToParent, edgeIdToParent;

int lca(int u, int v) {
    if (depthArr[u] < depthArr[v]) swap(u, v);
    int diff = depthArr[u] - depthArr[v];
    for (int j = 0; j < LOG; j++) {
        if (diff & (1 << j)) u = upTable[j][u];
    }
    if (u == v) return u;
    for (int j = LOG - 1; j >= 0; j--) {
        if (upTable[j][u] != upTable[j][v]) {
            u = upTable[j][u];
            v = upTable[j][v];
        }
    }
    return parentNode[u];
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    if (!(cin >> n >> m >> q)) return 0;
    eu.assign(m, 0);
    ev.assign(m, 0);
    ew.assign(m, 0);
    for (int i = 0; i < m; i++) cin >> eu[i] >> ev[i] >> ew[i];

    // One fixed MST T0 via Kruskal.
    vector<int> order(m);
    iota(order.begin(), order.end(), 0);
    sort(order.begin(), order.end(), [&](int a, int b) { return ew[a] < ew[b]; });
    DSU dsu(n);
    vector<char> inMst(m, 0);
    treeAdj.assign(n + 1, {});
    for (int id : order) {
        if (dsu.unite(eu[id], ev[id])) {
            inMst[id] = 1;
            treeAdj[eu[id]].push_back({ev[id], ew[id], id});
            treeAdj[ev[id]].push_back({eu[id], ew[id], id});
        }
    }

    // Parent/depth/edge-to-parent over T0 rooted at 1 (iterative), plus
    // binary-lifting ancestors for LCA queries.
    parentNode.assign(n + 1, 0);
    edgeWeightToParent.assign(n + 1, 0);
    edgeIdToParent.assign(n + 1, -1);
    depthArr.assign(n + 1, 0);
    vector<int> childOfEdge(m, -1);  // deeper endpoint of a tree edge
    {
        vector<char> seen(n + 1, 0);
        vector<int> stack = {1};
        seen[1] = 1;
        parentNode[1] = 1;
        while (!stack.empty()) {
            int u = stack.back();
            stack.pop_back();
            for (auto [v, w, id] : treeAdj[u]) {
                if (!seen[v]) {
                    seen[v] = 1;
                    parentNode[v] = u;
                    depthArr[v] = depthArr[u] + 1;
                    edgeWeightToParent[v] = w;
                    edgeIdToParent[v] = id;
                    childOfEdge[id] = v;
                    stack.push_back(v);
                }
            }
        }
    }
    upTable.assign(LOG, vector<int>(n + 1, 0));
    for (int v = 1; v <= n; v++) upTable[0][v] = parentNode[v];
    for (int j = 1; j < LOG; j++) {
        for (int v = 1; v <= n; v++) {
            upTable[j][v] = upTable[j - 1][ upTable[j - 1][v] ];
        }
    }

    RollbackDSU rdsu(n);
    vector<int> matchR(n + 1, -1), seenR(n + 1, 0), treeEdgeStamp(n + 1, 0);
    int visToken = 0;
    int setToken = 0;
    string out;
    out.reserve(q * 4);

    vector<int> setIds;
    vector<int> nonTree;
    vector<vector<int>> adjL;
    vector<int> touched;
    for (int qi = 0; qi < q; qi++) {
        int s;
        cin >> s;
        setIds.resize(s);
        for (int i = 0; i < s; i++) {
            int id;
            cin >> id;
            setIds[i] = id - 1;
        }
        setToken++;
        int checkpoint = rdsu.checkpoint();
        bool acyclic = true;
        nonTree.clear();
        for (int eid : setIds) {
            if (inMst[eid]) {
                treeEdgeStamp[childOfEdge[eid]] = setToken;
            } else {
                nonTree.push_back(eid);
            }
            if (!rdsu.unite(eu[eid], ev[eid])) acyclic = false;
        }
        bool ok = false;
        if (acyclic) {
            int L = (int)nonTree.size();
            adjL.assign(L, {});
            for (int i = 0; i < L; i++) {
                int eid = nonTree[i];
                int u = eu[eid], v = ev[eid], w = ew[eid];
                int wLca = lca(u, v);
                for (int x = u; depthArr[x] > depthArr[wLca]; x = parentNode[x]) {
                    if (edgeWeightToParent[x] == w && treeEdgeStamp[x] != setToken) {
                        adjL[i].push_back(x);
                    }
                }
                for (int x = v; depthArr[x] > depthArr[wLca]; x = parentNode[x]) {
                    if (edgeWeightToParent[x] == w && treeEdgeStamp[x] != setToken) {
                        adjL[i].push_back(x);
                    }
                }
            }
            vector<int> matchL(L, -1);
            touched.clear();
            function<bool(int)> dfs = [&](int u) -> bool {
                for (int child : adjL[u]) {
                    if (seenR[child] == visToken) continue;
                    seenR[child] = visToken;
                    if (matchR[child] == -1 || dfs(matchR[child])) {
                        if (matchR[child] == -1) touched.push_back(child);
                        matchR[child] = u;
                        matchL[u] = child;
                        return true;
                    }
                }
                return false;
            };
            ok = true;
            for (int i = 0; i < L; i++) {
                visToken++;
                if (!dfs(i)) {
                    ok = false;
                    break;
                }
            }
            for (int child : touched) matchR[child] = -1;
        }
        rdsu.rollback(checkpoint);
        out += ok ? "YES\n" : "NO\n";
    }
    cout << out;
}
```
