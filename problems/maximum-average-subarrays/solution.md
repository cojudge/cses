## Approach

With prefix sums `P`, the average of subarray `j+1..i` is `(P[i] - P[j]) / (i - j)`, the slope from prefix point `(j, P[j])` to `(i, P[i])`. Maintain the upper and lower convex hulls of prefix points seen so far; the maximum slope to the query point is attained on one of the two chains. On each chain the orientation signs `orient(Q, p_k, p_{k+1})` change at most once, so the tangent point is located by binary search, and endpoints plus transition neighbours are compared exactly (ties go to the smallest `j`, i.e. the longest subarray). Hulls are updated incrementally as points arrive in increasing `x`, each point entering and leaving each hull once; all comparisons use exact integer cross-multiplication (`__int128`).

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

using i128 = __int128_t;

// Compare slopes (P_i - P_a)/(i - a) vs (P_i - P_b)/(i - b) exactly.
// Returns +1 if slope to a is larger, -1 if smaller, 0 if equal.
int cmpSlope(long long Pi, int i, long long Pa, int a, long long Pb, int b) {
    i128 left = i128(Pi - Pa) * (i - b);
    i128 right = i128(Pi - Pb) * (i - a);
    if (left > right) return 1;
    if (left < right) return -1;
    return 0;
}

// orient(Q, A, B) sign for Q = (i, Pi), A = (a, Pa), B = (b, Pb).
int orientSign(long long Pi, int i, long long Pa, int a, long long Pb, int b) {
    i128 cross = i128(a - i) * (Pb - Pi) - i128(b - i) * (Pa - Pi);
    if (cross > 0) return 1;
    if (cross < 0) return -1;
    return 0;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<long long> pref(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        long long x;
        cin >> x;
        pref[i] = pref[i - 1] + x;
    }

    // Maintain upper and lower convex hulls of prefix points seen so
    // far. The maximum slope from query point (i, pref[i]) to prefix
    // points is attained on one of the two chains; on each chain the
    // orientation signs orient(Q, p_k, p_{k+1}) change at most once, so
    // the tangent point is found by binary search. Ties are resolved
    // towards the smallest j (longest subarray) by checking both
    // neighbours of the transition.
    vector<int> upper, lower;
    upper.push_back(0);
    lower.push_back(0);

    auto queryChain = [&](const vector<int>& chain, int i) {
        int m = (int)chain.size();
        if (m == 1) return chain[0];
        int firstSign = 0;
        for (int k = 0; k + 1 < m; k++) {
            int s = orientSign(pref[i], i, pref[chain[k]], chain[k],
                                pref[chain[k + 1]], chain[k + 1]);
            if (s != 0) {
                firstSign = s;
                break;
            }
        }
        vector<int> cand = {chain[0], chain[m - 1]};
        if (firstSign != 0) {
            int lo = 0, hi = m - 2, ans = -1;
            while (lo <= hi) {
                int mid = (lo + hi) / 2;
                int s = orientSign(pref[i], i, pref[chain[mid]], chain[mid],
                                    pref[chain[mid + 1]], chain[mid + 1]);
                if (s == 0 || (s > 0) != (firstSign > 0)) {
                    ans = mid;
                    hi = mid - 1;
                } else {
                    lo = mid + 1;
                }
            }
            if (ans != -1) {
                cand.push_back(chain[ans]);
                cand.push_back(chain[ans + 1]);
            } else {
                cand.push_back(chain[m - 2]);
                cand.push_back(chain[m - 1]);
            }
        }
        int best = cand[0];
        for (int j : cand) {
            int c = cmpSlope(pref[i], i, pref[j], j, pref[best], best);
            if (c > 0 || (c == 0 && j < best)) best = j;
        }
        return best;
    };

    for (int i = 1; i <= n; i++) {
        int candU = queryChain(upper, i);
        int candL = queryChain(lower, i);
        int best = candU;
        int c = cmpSlope(pref[i], i, pref[candL], candL, pref[candU], candU);
        if (c > 0 || (c == 0 && candL < candU)) best = candL;
        cout << (i - best) << (i == n ? '\n' : ' ');

        while (upper.size() >= 2) {
            int sz = (int)upper.size();
            int a = upper[sz - 2], b = upper[sz - 1];
            i128 left = i128(pref[b] - pref[a]) * (i - b);
            i128 right = i128(pref[i] - pref[b]) * (b - a);
            if (left <= right) upper.pop_back();
            else break;
        }
        upper.push_back(i);
        while (lower.size() >= 2) {
            int sz = (int)lower.size();
            int a = lower[sz - 2], b = lower[sz - 1];
            i128 left = i128(pref[b] - pref[a]) * (i - b);
            i128 right = i128(pref[i] - pref[b]) * (b - a);
            if (left >= right) lower.pop_back();
            else break;
        }
        lower.push_back(i);
    }
}
```
