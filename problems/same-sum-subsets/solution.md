## Approach

There are `2^n` subsets but their sums lie in `[0, Σx]` with `Σx ≤ 2^n − 2`, so by pigeonhole two distinct subsets share a sum; deleting their intersection yields two disjoint non-empty equal-sum subsets. Find such a collision incrementally: maintain a hash map from subset sum to a representative mask over the sorted elements, inserting sums with the next element and extracting the disjoint parts when a sum repeats. For near-superincreasing instances (where subset sums are too numerous), run a signed (+1/0/−1) assignment DP over the smaller half — collisions there, or negated matches against the other half found by bounded DFS, likewise yield disjoint equal-sum parts — with the uncapped incremental search as a last resort.

## Complexity Analysis

- **Time Complexity:** O(n · number of distinct subset sums) for the incremental passes (capped), plus the signed-half DP proportional to its distinct signed sums
- **Space Complexity:** O(number of distinct subset sums)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
int n;
vector<ll> xs; // sorted ascending
unsigned long long resA = 0, resB = 0;

bool extractFromMasks(unsigned long long maskX, unsigned long long maskY) {
    unsigned long long a = maskX & ~maskY;
    unsigned long long b = maskY & ~maskX;
    if (a == 0 || b == 0) return false;
    ll sa = 0, sb = 0;
    for (int i = 0; i < n; ++i) {
        if ((a >> i) & 1ULL) sa += xs[i];
        if ((b >> i) & 1ULL) sb += xs[i];
    }
    if (sa != sb || sa == 0) return false;
    resA = a;
    resB = b;
    return true;
}

bool incremental(ll cap) {
    unordered_map<ll, unsigned long long> mp;
    mp.reserve(1024);
    mp[0] = 0;
    vector<pair<ll, unsigned long long>> snapshot;
    for (int i = 0; i < n; ++i) {
        snapshot.assign(mp.begin(), mp.end());
        ll v = xs[i];
        for (auto& [s, mask] : snapshot) {
            ll ns = s + v;
            unsigned long long nmask = mask | (1ULL << i);
            auto it = mp.find(ns);
            if (it != mp.end()) {
                if (extractFromMasks(nmask, it->second)) return true;
            } else {
                mp[ns] = nmask;
                if ((ll)mp.size() > cap) return false;
            }
        }
    }
    return false;
}

using MaskPair = pair<unsigned long long, unsigned long long>;
unordered_map<ll, MaskPair> firstHalfMap;
ll dfsBudget = 0;

// Signed-assignment DP over the first halfSize smallest elements.
bool signedHalfDp(int halfSize, ll cap) {
    firstHalfMap.reserve(1024);
    firstHalfMap[0] = {0, 0};
    vector<pair<ll, MaskPair>> snapshot;
    for (int ii = 0; ii < halfSize; ++ii) {
        snapshot.assign(firstHalfMap.begin(), firstHalfMap.end());
        ll v = xs[ii];
        for (auto& [s, pr] : snapshot) {
            MaskPair cur1{pr.first | (1ULL << ii), pr.second};
            ll ns1 = s + v;
            auto it1 = firstHalfMap.find(ns1);
            if (it1 != firstHalfMap.end()) {
                if (extractFromMasks(cur1.first | it1->second.second,
                                     cur1.second | it1->second.first)) return true;
            } else {
                firstHalfMap[ns1] = cur1;
                if ((ll)firstHalfMap.size() > cap) return false;
            }
            MaskPair cur2{pr.first, pr.second | (1ULL << ii)};
            ll ns2 = s - v;
            auto it2 = firstHalfMap.find(ns2);
            if (it2 != firstHalfMap.end()) {
                if (extractFromMasks(cur2.first | it2->second.second,
                                     cur2.second | it2->second.first)) return true;
            } else {
                firstHalfMap[ns2] = cur2;
                if ((ll)firstHalfMap.size() > cap) return false;
            }
        }
    }
    return false;
}

bool dfsCross(int pos, ll sum, unsigned long long plus, unsigned long long minus) {
    if (dfsBudget-- <= 0) return false;
    auto it = firstHalfMap.find(-sum);
    if (it != firstHalfMap.end()) {
        if (extractFromMasks(plus | it->second.first, minus | it->second.second)) return true;
    }
    if (pos >= n) return false;
    if (dfsCross(pos + 1, sum + xs[pos], plus | (1ULL << pos), minus)) return true;
    if (dfsCross(pos + 1, sum, plus, minus)) return true;
    if (dfsCross(pos + 1, sum - xs[pos], plus, minus | (1ULL << pos))) return true;
    return false;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    if (!(cin >> n)) return 0;
    vector<ll> x(n);
    for (int i = 0; i < n; ++i) cin >> x[i];
    sort(x.begin(), x.end());
    xs = x;

    // sum(x) <= 2^n - 2 guarantees two distinct subsets with equal
    // sum (pigeonhole); removing the intersection gives disjoint
    // equal-sum subsets. Find a collision incrementally, then by
    // signed-assignment DP over the smaller half matched against
    // the other half.
    bool found = incremental(2000000LL);
    int halfSize = n / 2;
    if (!found) found = signedHalfDp(halfSize, 6000000LL);
    if (!found && halfSize < n) {
        dfsBudget = 200000000LL;
        found = dfsCross(halfSize, 0, 0, 0);
    }
    if (!found) found = incremental((ll)4e18);

    if (!found) {
        cout << "IMPOSSIBLE\n";
        return 0;
    }
    for (unsigned long long mask : {resA, resB}) {
        int cnt = __builtin_popcountll(mask);
        cout << cnt << '\n';
        bool first = true;
        for (int i = 0; i < n; ++i) {
            if ((mask >> i) & 1ULL) {
                if (!first) cout << ' ';
                cout << xs[i];
                first = false;
            }
        }
        cout << '\n';
    }
    return 0;
}
```
