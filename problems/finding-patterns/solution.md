## Approach

Preprocess the string once so that each pattern can be checked in time proportional to its length (times a logarithm). In a suffix array, the suffixes are sorted, so the suffixes that start with a pattern `p` form one contiguous block. A binary search comparing `p` with the first `|p|` characters of the middle suffix finds that block, and `p` occurs iff the block is non-empty. Build the suffix array by prefix doubling: sort suffixes by their first `2^j` characters using the ranks of the previous round. (A suffix automaton is an alternative: `p` occurs iff it can be read along its transitions from the start state.) Searching for each pattern naively in the whole string would cost O(n) per pattern, too slow for `5·10^5` patterns.

## Complexity Analysis

- **Time Complexity:** O(n log² n + Σ|p| log n)
- **Space Complexity:** O(n)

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

    string p;
    while (k--) {
        cin >> p;
        auto [lo, hi] = matchRange(s, sa, p);
        cout << (lo < hi ? "YES" : "NO") << '\n';
    }
}
```
