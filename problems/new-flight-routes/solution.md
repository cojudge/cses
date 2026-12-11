## Approach

Contract strongly connected components (iterative Kosaraju). If there is one component, no flights are needed. Otherwise, with `p` source components and `q` sink components in the condensation DAG, at least `max(p, q)` new flights are necessary — every source component needs a new incoming flight and every sink component a new outgoing one — and this bound is attainable. Compute a maximum matching between source and sink components linked by reachability, as a flow through the condensation DAG (super-source to sources and sinks to super-sink with capacity 1, DAG edges with infinite capacity), and decompose it into source-to-sink paths. Cycle the matched sinks to the next matched sources; pair up the remaining unmatched sinks and sources cyclically (or attach them all to the first matched pair when only one side remains). Every component lies on a path from some source to some sink, so the added edges put all components on one directed cycle through the matched pairs and strongly connect the whole graph, using exactly `max(p, q)` flights.

## Complexity Analysis

- **Time Complexity:** O(n + m) for the components, plus the flow computation on the condensation DAG
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Dinic {
    struct Edge {
        int to, rev, cap;
    };
    int N;
    vector<vector<Edge>> G;
    vector<int> level, it;
    explicit Dinic(int n) : N(n), G(n), level(n), it(n) {}
    // Returns {from, index in G[from]} of the forward edge.
    pair<int, int> addEdge(int fr, int to, int cap) {
        int idx = (int)G[fr].size();
        int revIdx = (int)G[to].size();
        G[fr].push_back({to, revIdx, cap});
        G[to].push_back({fr, idx, 0});
        return {fr, idx};
    }
    bool bfs(int s, int t) {
        fill(level.begin(), level.end(), -1);
        vector<int> q(N);
        int qh = 0, qt = 0;
        level[s] = 0;
        q[qt++] = s;
        while (qh < qt) {
            int v = q[qh++];
            for (auto& e : G[v]) {
                if (e.cap > 0 && level[e.to] < 0) {
                    level[e.to] = level[v] + 1;
                    q[qt++] = e.to;
                }
            }
        }
        return level[t] >= 0;
    }
    int dfs(int v, int t, int f) {
        if (v == t) return f;
        for (int& i = it[v]; i < (int)G[v].size(); ++i) {
            Edge& e = G[v][i];
            if (e.cap > 0 && level[v] < level[e.to]) {
                int d = dfs(e.to, t, min(f, e.cap));
                if (d > 0) {
                    e.cap -= d;
                    G[e.to][e.rev].cap += d;
                    return d;
                }
            }
        }
        return 0;
    }
    int maxFlow(int s, int t) {
        int flow = 0;
        const int INF = 1e9;
        while (bfs(s, t)) {
            fill(it.begin(), it.end(), 0);
            int f;
            while ((f = dfs(s, t, INF)) > 0) flow += f;
        }
        return flow;
    }
    int edgeFlow(pair<int, int> ref, int initCap) const {
        return initCap - G[ref.first][ref.second].cap;
    }
    void consumeFlow(pair<int, int> ref) { G[ref.first][ref.second].cap++; }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<int>> adj(n + 1), radj(n + 1);
    vector<pair<int, int>> edges;
    edges.reserve(m);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        edges.push_back({a, b});
        adj[a].push_back(b);
        radj[b].push_back(a);
    }

    // Kosaraju first pass (iterative frames) for finishing times.
    vector<char> used(n + 1, 0);
    vector<int> order;
    order.reserve(n);
    struct Frame {
        int u;
        size_t idx;
    };
    vector<Frame> stack;
    for (int s = 1; s <= n; s++) {
        if (used[s]) continue;
        used[s] = 1;
        stack.push_back({s, 0});
        while (!stack.empty()) {
            Frame& fr = stack.back();
            int u = fr.u;
            if (fr.idx < adj[u].size()) {
                int v = adj[u][fr.idx++];
                if (!used[v]) {
                    used[v] = 1;
                    stack.push_back({v, 0});
                }
            } else {
                order.push_back(u);
                stack.pop_back();
            }
        }
    }
    // Second pass assigns components.
    vector<int> comp(n + 1, -1), compRep;
    vector<int> stack2;
    for (int i = n - 1; i >= 0; i--) {
        int s = order[i];
        if (comp[s] != -1) continue;
        int id = (int)compRep.size();
        compRep.push_back(s);
        comp[s] = id;
        stack2.push_back(s);
        while (!stack2.empty()) {
            int u = stack2.back();
            stack2.pop_back();
            for (int v : radj[u]) {
                if (comp[v] == -1) {
                    comp[v] = id;
                    stack2.push_back(v);
                }
            }
        }
    }
    int C = (int)compRep.size();
    if (C == 1) {
        cout << 0 << '\n';
        return 0;
    }

    // Condensation DAG (deduplicated edges).
    vector<long long> packed;
    packed.reserve(edges.size());
    for (auto [a, b] : edges) {
        int ca = comp[a], cb = comp[b];
        if (ca != cb) packed.push_back(((long long)ca << 32) | (unsigned int)cb);
    }
    sort(packed.begin(), packed.end());
    packed.erase(unique(packed.begin(), packed.end()), packed.end());
    vector<vector<int>> compAdj(C);
    vector<int> indeg(C, 0), outdeg(C, 0);
    struct CompEdgeRef {
        pair<int, int> ref;
        int to;
    };
    vector<vector<CompEdgeRef>> compEdgeRefs(C);
    vector<pair<int, int>> compEdges;
    for (long long key : packed) {
        int ca = (int)(key >> 32);
        int cb = (int)key;
        compAdj[ca].push_back(cb);
        indeg[cb]++;
        outdeg[ca]++;
        compEdges.push_back({ca, cb});
    }
    vector<int> sources, sinks;
    vector<char> isSource(C, 0), isSink(C, 0);
    for (int c = 0; c < C; c++) {
        if (indeg[c] == 0) {
            sources.push_back(c);
            isSource[c] = 1;
        }
        if (outdeg[c] == 0) {
            sinks.push_back(c);
            isSink[c] = 1;
        }
    }

    // Maximum matching between source and sink components by
    // reachability, computed as a flow: super-source -> source comps
    // (cap 1), condensation edges (cap INF), sink comps -> super-sink
    // (cap 1). Integral flow decomposes into source-to-sink paths.
    vector<pair<int, int>> pairs;
    if ((int)min(sources.size(), sinks.size()) == 1) {
        pairs.push_back({sources[0], sinks[0]});
    } else {
        int SS = 0, TT = 1;
        auto nodeId = [&](int c) { return c + 2; };
        Dinic dinic(C + 2);
        const int INFCAP = C + 5;
        vector<pair<int, int>> sourceRef(C, {-1, -1}), sinkRef(C, {-1, -1});
        for (int s : sources) sourceRef[s] = dinic.addEdge(SS, nodeId(s), 1);
        for (int t : sinks) sinkRef[t] = dinic.addEdge(nodeId(t), TT, 1);
        for (auto [ca, cb] : compEdges) {
            auto ref = dinic.addEdge(nodeId(ca), nodeId(cb), INFCAP);
            compEdgeRefs[ca].push_back({ref, cb});
        }
        dinic.maxFlow(SS, TT);

        vector<int> cursor(C, 0);
        for (int s : sources) {
            if (dinic.edgeFlow(sourceRef[s], 1) == 0) continue;
            int cur = s;
            while (true) {
                if (isSink[cur] && dinic.edgeFlow(sinkRef[cur], 1) > 0) {
                    dinic.consumeFlow(sinkRef[cur]);
                    pairs.push_back({s, cur});
                    break;
                }
                bool advanced = false;
                while (cursor[cur] < (int)compEdgeRefs[cur].size()) {
                    auto& cer = compEdgeRefs[cur][cursor[cur]];
                    if (dinic.edgeFlow(cer.ref, INFCAP) > 0) {
                        dinic.consumeFlow(cer.ref);
                        cur = cer.to;
                        advanced = true;
                        break;
                    }
                    cursor[cur]++;
                }
                if (!advanced) break;  // should not happen for a flow unit
            }
        }
    }

    vector<char> matchedSource(C, 0), matchedSink(C, 0);
    for (auto& pr : pairs) {
        matchedSource[pr.first] = 1;
        matchedSink[pr.second] = 1;
    }
    vector<pair<int, int>> added;
    int k = (int)pairs.size();
    for (int i = 0; i < k; i++) {
        added.push_back({pairs[i].second, pairs[(i + 1) % k].first});
    }
    vector<int> unmatchedSources, unmatchedSinks;
    for (int s : sources) if (!matchedSource[s]) unmatchedSources.push_back(s);
    for (int t : sinks) if (!matchedSink[t]) unmatchedSinks.push_back(t);
    int a = (int)unmatchedSources.size(), b = (int)unmatchedSinks.size();
    if (a > 0 && b > 0) {
        for (int i = 0; i < max(a, b); i++) {
            added.push_back({unmatchedSinks[i % b], unmatchedSources[(i + 1) % a]});
        }
    } else if (a > 0) {
        for (int s : unmatchedSources) added.push_back({pairs[0].second, s});
    } else if (b > 0) {
        for (int t : unmatchedSinks) added.push_back({t, pairs[0].first});
    }

    cout << added.size() << '\n';
    for (auto [fromComp, toComp] : added) {
        cout << compRep[fromComp] << ' ' << compRep[toComp] << '\n';
    }
}
```
