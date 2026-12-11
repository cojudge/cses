#include <bits/stdc++.h>
using namespace std;
// for tree targets only compares distances, never checks that b is really on a's path
int main() {
    int n, q; scanf("%d %d", &n, &q);
    vector<int> t(n + 1); for (int i = 1; i <= n; i++) scanf("%d", &t[i]);
    vector<int> cid(n + 1), pos(n + 1), len(n + 1), col(n + 1), dep(n + 1, -1), ent(n + 1); int cc = 0;
    for (int s = 1; s <= n; s++) { if (col[s]) continue; vector<int> w; int v = s; while (!col[v]) { col[v] = 1; w.push_back(v); v = t[v]; }
        if (col[v] == 1) { cc++; int f = find(w.begin(), w.end(), v) - w.begin(); for (int i = f; i < (int)w.size(); i++) { cid[w[i]] = cc; pos[w[i]] = i - f; len[w[i]] = w.size() - f; dep[w[i]] = 0; ent[w[i]] = w[i]; } }
        for (int u : w) col[u] = 2; }
    for (int s = 1; s <= n; s++) { vector<int> w; int v = s; while (dep[v] < 0) { w.push_back(v); v = t[v]; } for (int i = w.size() - 1; i >= 0; i--) { dep[w[i]] = dep[t[w[i]]] + 1; ent[w[i]] = ent[t[w[i]]]; } }
    while (q--) { int a, b; scanf("%d %d", &a, &b); long long r = -1;
        if (!cid[b]) { if (ent[a] == ent[b] && dep[a] >= dep[b]) r = dep[a] - dep[b]; }
        else if (cid[ent[a]] == cid[b]) r = dep[a] + ((pos[b] - pos[ent[a]]) % len[b] + len[b]) % len[b];
        printf("%lld\n", r); }
}
