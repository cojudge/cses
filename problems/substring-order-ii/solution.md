## Approach

Build the answer one letter at a time, keeping the block `[lo, hi)` of the suffix array whose suffixes start with the current prefix `P` (of length `d`). Among all substrings starting with `P`, the copies of `P` itself come first, one per occurrence, so `hi − lo` of them. If `k` is at most that, the answer is `P`. Otherwise skip them and look at the extensions. Inside the block, the suffixes are grouped by their next character `s[sa[i] + d]` in increasing order, and each group is found by binary search. The group for character `c` contains `Σ (n − sa[i] − d)` substrings that start with `P + c`, computed in O(1) from prefix sums of suffix lengths. Skip groups while `k` is larger, then descend into the right one. Each step adds one letter, and `k` needs 64 bits.

## Complexity Analysis

- **Time Complexity:** O(n log n + |answer| · σ log n), with σ = 26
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

int main() {
    string s;
    long long k;
    cin >> s >> k;
    int n = s.size();
    vector<int> sa = suffixArray(s);
    // lengthPrefix[i] = sum of the lengths of suffixes sa[0..i-1]
    vector<long long> lengthPrefix(n + 1, 0);
    for (int i = 0; i < n; i++) lengthPrefix[i + 1] = lengthPrefix[i] + (n - sa[i]);

    // Invariant: suffixes sa[lo..hi) are exactly those starting with the current answer prefix
    // (of length depth), and k counts within the substrings that start with this prefix.
    string answer;
    int lo = 0, hi = n, depth = 0;
    while (true) {
        if (depth > 0) {
            long long equal = hi - lo;  // one occurrence of the prefix itself per suffix in the block
            if (k <= equal) break;
            k -= equal;
        }
        // Skip the suffix that ends exactly here (it is the smallest in the block, at most one).
        int from = lo;
        while (from < hi && n - sa[from] == depth) from++;
        // Sub-blocks by the next character, in increasing order.
        for (int i = from; i < hi;) {
            char c = s[sa[i] + depth];
            int a = i, b = hi;  // find the end of the run of character c
            while (a < b) {
                int mid = (a + b) / 2;
                if (s[sa[mid] + depth] == c) a = mid + 1;
                else b = mid;
            }
            int end = a;
            // substrings that start with prefix + c (length > depth), counted with multiplicity
            long long count = (lengthPrefix[end] - lengthPrefix[i]) - (long long)depth * (end - i);
            if (k <= count) {
                answer += c;
                lo = i;
                hi = end;
                depth++;
                break;
            }
            k -= count;
            i = end;
        }
    }
    cout << answer << '\n';
}
```
