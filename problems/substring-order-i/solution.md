## Approach

List the distinct substrings by walking the suffix array. Suffix `sa[i]` has prefixes of lengths `1 .. n − sa[i]`. Those of length at most `lcp[i]` (the LCP with the previous suffix) were already listed, while the ones of lengths `lcp[i] + 1 .. n − sa[i]` are new. The new ones are larger than every substring listed before (the suffixes are sorted) and increase with their length. So the lexicographic list is exactly these groups, one suffix after another. Skip whole groups while `k` exceeds their size; inside the right group the answer is the prefix of length `lcp[i] + k` of the current suffix. `k` can reach `5·10^9`, so use 64-bit integers.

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
    long long k;
    cin >> s >> k;
    int n = s.size();
    vector<int> sa = suffixArray(s), lcp = lcpArray(s, sa);
    // In suffix array order, suffix sa[i] adds the new distinct substrings of lengths
    // lcp[i] + 1 .. n - sa[i], all larger than everything listed before and increasing with length.
    for (int i = 0; i < n; i++) {
        long long fresh = (n - sa[i]) - lcp[i];
        if (k <= fresh) {
            cout << s.substr(sa[i], lcp[i] + k) << '\n';
            return 0;
        }
        k -= fresh;
    }
}
```
