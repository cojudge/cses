## Approach

The requests form a directed graph, and the flights to add must realize at least its reachability relation with as few edges as possible — a minimum equivalent graph. Contract strongly connected components (Kosaraju's algorithm, iterative): a component of size `s > 1` needs exactly `s` flights arranged in a directed cycle, and a singleton needs none. Between components, the condensation is a DAG and only its cover edges (the transitive reduction) are needed: an edge `u -> v` is redundant exactly when `v` is reachable from `u` through a different successor. Reachable sets are computed as bitsets in reverse topological order — an edge is redundant when at least two successor reachable sets contain its head — and each bitset is freed after its last predecessor has been processed.

## Complexity Analysis

- **Time Complexity:** O(n + m) for the components, plus O(m · C / 64) word operations for the transitive reduction
- **Space Complexity:** O(n + m) plus the live frontier of bitsets

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<int>> adj(n + 1), radj(n + 1);
    vector<pair<int, int>> requests;
    requests.reserve(m);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        requests.push_back({a, b});
        adj[a].push_back(b);
        radj[b].push_back(a);
    }

    // Kosaraju first pass (iterative, explicit frames) for finishing times.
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

    // Second pass on the reversed graph assigns the components.
    vector<int> comp(n + 1, -1), compSize;
    vector<int> stack2;
    for (int i = n - 1; i >= 0; i--) {
        int s = order[i];
        if (comp[s] != -1) continue;
        int id = (int)compSize.size();
        int sz = 0;
        comp[s] = id;
        stack2.push_back(s);
        while (!stack2.empty()) {
            int u = stack2.back();
            stack2.pop_back();
            sz++;
            for (int v : radj[u]) {
                if (comp[v] == -1) {
                    comp[v] = id;
                    stack2.push_back(v);
                }
            }
        }
        compSize.push_back(sz);
    }
    int C = (int)compSize.size();

    // Condensation DAG edges (deduplicated). Inside a nontrivial
    // component a directed cycle through its vertices (size edges) makes
    // it strongly connected, and fewer edges cannot; those edges are
    // counted here and handled independently of the DAG edges below.
    vector<long long> packed;
    packed.reserve(requests.size());
    for (auto [a, b] : requests) {
        int ca = comp[a], cb = comp[b];
        if (ca != cb) packed.push_back(((long long)ca << 32) | (unsigned int)cb);
    }
    sort(packed.begin(), packed.end());
    packed.erase(unique(packed.begin(), packed.end()), packed.end());

    vector<vector<int>> compAdj(C);
    vector<int> indeg(C, 0);
    for (long long key : packed) {
        int ca = (int)(key >> 32);
        int cb = (int)key;
        compAdj[ca].push_back(cb);
        indeg[cb]++;
    }

    // Kahn topological order of the condensation DAG.
    vector<int> predRemaining = indeg;
    vector<int> topo;
    topo.reserve(C);
    vector<int> queue;
    for (int i = 0; i < C; i++) {
        if (indeg[i] == 0) queue.push_back(i);
    }
    for (size_t qh = 0; qh < queue.size(); qh++) {
        int u = queue[qh];
        topo.push_back(u);
        for (int v : compAdj[u]) {
            if (--indeg[v] == 0) queue.push_back(v);
        }
    }

    long long answer = 0;
    for (int sz : compSize) {
        if (sz > 1) answer += sz;
    }

    // Transitive reduction of the condensation DAG with bitsets in
    // reverse topological order. Edge u -> v is redundant exactly when
    // v is also reachable from u through a different successor, i.e.
    // when at least two successor reachable-sets contain v. Bitsets are
    // freed once their last predecessor has been processed.
    int words = (C + 63) / 64;
    vector<vector<unsigned long long>> bits(C);
    vector<unsigned long long> seenOnce(words), seenTwice(words);
    for (int ti = C - 1; ti >= 0; ti--) {
        int u = topo[ti];
        const auto& succ = compAdj[u];
        vector<unsigned long long> own(words, 0ULL);
        for (int v : succ) {
            const auto& bv = bits[v];
            for (int w = 0; w < words; w++) own[w] |= bv[w];
        }
        if (succ.size() <= 1) {
            answer += (long long)succ.size();
        } else if (succ.size() <= 128) {
            for (int v : succ) {
                bool redundant = false;
                for (int wnode : succ) {
                    if (wnode == v) continue;
                    if ((bits[wnode][v >> 6] >> (v & 63)) & 1ULL) {
                        redundant = true;
                        break;
                    }
                }
                if (!redundant) answer++;
            }
        } else {
            fill(seenOnce.begin(), seenOnce.end(), 0ULL);
            fill(seenTwice.begin(), seenTwice.end(), 0ULL);
            for (int wnode : succ) {
                const auto& bv = bits[wnode];
                for (int w = 0; w < words; w++) {
                    seenTwice[w] |= seenOnce[w] & bv[w];
                    seenOnce[w] |= bv[w];
                }
            }
            for (int v : succ) {
                if (!((seenTwice[v >> 6] >> (v & 63)) & 1ULL)) answer++;
            }
        }
        own[u >> 6] |= 1ULL << (u & 63);
        for (int v : succ) {
            if (--predRemaining[v] == 0) {
                vector<unsigned long long>().swap(bits[v]);
            }
        }
        if (predRemaining[u] > 0) bits[u] = move(own);
    }

    cout << answer << '\n';
}
```
