## Approach

As in the first version, let `best[i]` be the minimum total time of a play that kills monster `i`; the previously killed monster `j` determines the skill factor paid for monster `i`, giving `best[i] = min_j (best[j] + s[i] * f[j])` with the initial skill as a virtual `j = 0`, and the answer is `best[n]`. Each candidate `j` is a line `y = f[j] * X + best[j]` evaluated at `X = s[i]`. Without the monotonicity of the first version, lines are inserted and queried in arbitrary order with a Li Chao segment tree over the coordinate-compressed strengths: insertion keeps the better line at the segment midpoint and pushes the other toward the side where it can still win, and a point query takes the minimum along the search path. Costs fit in 64 bits (at most about 2·10^17).

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const long long INF = (long long)4e18;

struct Line {
    long long m = 0;   // slope
    long long b = INF; // intercept
    long long eval(long long x) const { return m * x + b; }
};

struct LiChao {
    int n;                 // number of distinct query x-coordinates
    vector<long long> xs;  // sorted unique strengths
    vector<Line> seg;
    explicit LiChao(const vector<long long>& coords) {
        xs = coords;
        sort(xs.begin(), xs.end());
        xs.erase(unique(xs.begin(), xs.end()), xs.end());
        n = (int)xs.size();
        seg.assign(4 * n + 4, Line());
    }
    int indexOf(long long x) const {
        return (int)(lower_bound(xs.begin(), xs.end(), x) - xs.begin());
    }
    void addLine(Line nw, int node, int l, int r) {
        int mid = (l + r) / 2;
        Line cur = seg[node];
        if (nw.eval(xs[mid]) < cur.eval(xs[mid])) swap(nw, cur);
        seg[node] = cur;  // cur is better at xs[mid]; nw continues down
        if (l == r) return;
        if (nw.eval(xs[l]) < cur.eval(xs[l])) {
            addLine(nw, node * 2, l, mid);
        } else if (nw.eval(xs[r]) < cur.eval(xs[r])) {
            addLine(nw, node * 2 + 1, mid + 1, r);
        }
    }
    void addLine(Line nw) { addLine(nw, 1, 0, n - 1); }
    long long query(int idx) const {
        long long res = INF;
        int node = 1, l = 0, r = n - 1;
        while (true) {
            res = min(res, seg[node].eval(xs[idx]));
            if (l == r) break;
            int mid = (l + r) / 2;
            if (idx <= mid) {
                node = node * 2;
                r = mid;
            } else {
                node = node * 2 + 1;
                l = mid + 1;
            }
        }
        return res;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long x0;
    if (!(cin >> n >> x0)) return 0;
    vector<long long> s(n), f(n);
    for (auto& v : s) cin >> v;
    for (auto& v : f) cin >> v;

    LiChao lichao(s);
    lichao.addLine({x0, 0});  // escaping everything so far
    long long answer = 0;
    for (int i = 0; i < n; i++) {
        // best[i] = min over previous kills j (and the initial skill) of
        // best[j] + s[i] * f[j]: one line per j evaluated at s[i].
        long long best = lichao.query(lichao.indexOf(s[i]));
        if (i == n - 1) {
            answer = best;
        } else {
            lichao.addLine({f[i], best});
        }
    }
    cout << answer << '\n';
}
```
