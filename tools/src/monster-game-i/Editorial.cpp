#include <bits/stdc++.h>
using namespace std;

struct Line {
    long long m, b;  // y = m * x + b
    long long eval(long long x) const { return m * x + b; }
};

// True when l2 is unnecessary between l1 and l3: intersection(l1, l2) is
// at or after intersection(l2, l3). Slopes are strictly decreasing here
// (equal slopes are merged on insertion), so both denominators below are
// positive and the cross-multiplication is exact in __int128.
bool isBad(const Line& l1, const Line& l2, const Line& l3) {
    __int128 left = __int128(l2.b - l1.b) * (l2.m - l3.m);
    __int128 right = __int128(l3.b - l2.b) * (l1.m - l2.m);
    return left >= right;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long x0;
    if (!(cin >> n >> x0)) return 0;
    vector<long long> s(n), f(n);
    for (auto& v : s) cin >> v;
    for (auto& v : f) cin >> v;

    deque<Line> hull;
    auto addLine = [&](Line nw) {
        if (!hull.empty() && hull.back().m == nw.m) {
            if (nw.b >= hull.back().b) return;  // dominated: skip it
            hull.pop_back();                    // dominated: drop the old one
        }
        while (hull.size() >= 2
               && isBad(hull[hull.size() - 2], hull[hull.size() - 1], nw)) {
            hull.pop_back();
        }
        hull.push_back(nw);
    };
    auto query = [&](long long x) {
        while (hull.size() >= 2 && hull[1].eval(x) <= hull[0].eval(x)) {
            hull.pop_front();
        }
        return hull[0].eval(x);
    };

    addLine({x0, 0});  // "previous kill" is escaping everything so far
    long long answer = 0;
    for (int i = 0; i < n; i++) {
        // best[i] = min over previous kills j (and the initial skill) of
        // best[j] + s[i] * f[j]: one line per j, evaluated at s[i].
        long long best = query(s[i]);
        if (i == n - 1) {
            answer = best;
        } else {
            // Slopes f[i] arrive nonincreasing and queries s[i] are
            // nondecreasing, so the monotone hull remains valid.
            addLine({f[i], best});
        }
    }
    cout << answer << '\n';
}
