## Approach

Build the suffix array of the string. The suffixes that start with a pattern `p` form one contiguous block of the suffix array, found by two binary searches. The first occurrence of `p` is the smallest starting index among them. To get that minimum in O(1), precompute a sparse table of range minimums over the suffix array. Print the minimum plus one (positions are 1-indexed), or `-1` for an empty block. (In a suffix automaton, store for each state the first end position of its substrings: the answer is `firstEnd − |p| + 2`.)

## Complexity Analysis

- **Time Complexity:** O(n log² n + Σ|p| log n)
- **Space Complexity:** O(n log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Suffix array by prefix doubling with radix-style sorting of (rank, rank + k) pairs.
vector<int> buildSuffixArray(const string &s) {
    int n = s.size();
    vector<int> sa(n), rank(n), tmp(n);
    iota(sa.begin(), sa.end(), 0);
    for (int i = 0; i < n; i++) rank[i] = s[i];
    for (int k = 1;; k <<= 1) {
        auto key = [&](int i) { return make_pair(rank[i], i + k < n ? rank[i + k] : -1); };
        sort(sa.begin(), sa.end(), [&](int a, int b) { return key(a) < key(b); });
        tmp[sa[0]] = 0;
        for (int i = 1; i < n; i++) tmp[sa[i]] = tmp[sa[i - 1]] + (key(sa[i - 1]) < key(sa[i]));
        rank = tmp;
        if (rank[sa[n - 1]] == n - 1) break;  // all ranks distinct
    }
    return sa;
}

// Block [lo, hi) of suffixes (in sorted order) that start with pattern p.
pair<int, int> matchRange(const string &s, const vector<int> &sa, const string &p) {
    int n = s.size();
    auto compare = [&](int suffix) {  // <0: suffix < p (on |p| chars), 0: starts with p, >0: greater
        return s.compare(suffix, min((int)p.size(), n - suffix), p, 0, p.size());
    };
    int lo = 0, hi = n;
    while (lo < hi) {  // first suffix not smaller than p
        int mid = (lo + hi) / 2;
        if (compare(sa[mid]) < 0) lo = mid + 1;
        else hi = mid;
    }
    int start = lo;
    hi = n;
    while (lo < hi) {  // first suffix greater than every string starting with p
        int mid = (lo + hi) / 2;
        // within [start, n) suffixes are >= p; advance while the suffix starts with p
        bool startsWith = n - sa[mid] >= (int)p.size() && s.compare(sa[mid], p.size(), p) == 0;
        if (startsWith) lo = mid + 1;
        else hi = mid;
    }
    return {start, lo};
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    int k;
    cin >> s >> k;
    int n = s.size();
    vector<int> sa = buildSuffixArray(s);

    // Sparse table over sa for the smallest starting index in a block.
    int levels = 1;
    while ((1 << levels) <= n) levels++;
    vector<vector<int>> minStart(levels, sa);
    for (int j = 1; j < levels; j++)
        for (int i = 0; i + (1 << j) <= n; i++)
            minStart[j][i] = min(minStart[j - 1][i], minStart[j - 1][i + (1 << (j - 1))]);
    string p;
    while (k--) {
        cin >> p;
        auto [lo, hi] = matchRange(s, sa, p);
        if (lo == hi) {
            cout << -1 << '\n';
        } else {
            int j = 31 - __builtin_clz(hi - lo);
            cout << min(minStart[j][lo], minStart[j][hi - (1 << j)]) + 1 << '\n';
        }
    }
}
```
