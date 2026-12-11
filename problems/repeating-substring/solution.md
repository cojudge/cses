## Approach

A substring occurs at two different positions exactly when it is a common prefix of two different suffixes. For two suffixes, the longest common prefix is maximal among neighbours in sorted order, so the longest repeating substring has length `max lcp[i]` over the LCP array of the suffix array. It is the prefix of length `lcp[i]` of suffix `sa[i]` for an index `i` achieving the maximum. If the maximum is 0, no letter repeats and the answer is `-1`. Occurrences may overlap (as in `abab` inside `ababab`), which the suffix approach handles naturally.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Suffix array (prefix doubling with counting sort, O(n log n)) and Kasai LCP.
vector<int> suffixArray(const string &s) {
    int n = s.size(), classes = 256;
    vector<int> sa(n), rank(n), tmp(n), count(max(n, 256) + 1);
    for (int i = 0; i < n; i++) count[(unsigned char)s[i]]++;
    for (int i = 1; i < 256; i++) count[i] += count[i - 1];
    for (int i = n - 1; i >= 0; i--) sa[--count[(unsigned char)s[i]]] = i;
    for (int i = 0; i < n; i++) rank[i] = (unsigned char)s[i];
    for (int k = 1; k < n; k <<= 1) {
        // sort by second key: suffixes without a second half first, then by rank of i + k
        vector<int> bySecond;
        bySecond.reserve(n);
        for (int i = n - k; i < n; i++) bySecond.push_back(i);
        for (int i : sa) if (i >= k) bySecond.push_back(i - k);
        // stable counting sort by first key
        fill(count.begin(), count.end(), 0);
        for (int i = 0; i < n; i++) count[rank[i]]++;
        for (int i = 1; i < (int)count.size(); i++) count[i] += count[i - 1];
        for (int j = n - 1; j >= 0; j--) sa[--count[rank[bySecond[j]]]] = bySecond[j];
        tmp[sa[0]] = 0;
        classes = 1;
        for (int j = 1; j < n; j++) {
            int a = sa[j - 1], b = sa[j];
            int a2 = a + k < n ? rank[a + k] : -1, b2 = b + k < n ? rank[b + k] : -1;
            if (rank[a] != rank[b] || a2 != b2) classes++;
            tmp[b] = classes - 1;
        }
        rank.swap(tmp);
        if (classes == n) break;
    }
    return sa;
}

// lcp[i] = longest common prefix of suffixes sa[i-1] and sa[i] (lcp[0] = 0).
vector<int> lcpArray(const string &s, const vector<int> &sa) {
    int n = s.size();
    vector<int> rank(n), lcp(n, 0);
    for (int i = 0; i < n; i++) rank[sa[i]] = i;
    int h = 0;
    for (int i = 0; i < n; i++) {
        if (rank[i] == 0) { h = 0; continue; }
        int j = sa[rank[i] - 1];
        while (i + h < n && j + h < n && s[i + h] == s[j + h]) h++;
        lcp[rank[i]] = h;
        if (h > 0) h--;
    }
    return lcp;
}

int main() {
    string s;
    cin >> s;
    vector<int> sa = suffixArray(s), lcp = lcpArray(s, sa);
    // A repeating substring is a common prefix of two suffixes; adjacent suffixes give the longest.
    int best = max_element(lcp.begin(), lcp.end()) - lcp.begin();
    if (lcp[best] == 0) cout << -1 << '\n';
    else cout << s.substr(sa[best], lcp[best]) << '\n';
}
```
