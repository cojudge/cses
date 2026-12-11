## Approach

With prefix xors `p[0] = 0` and `p[i] = p[i−1] xor x[i]`, the xor of subarray `x[l..r]` is `p[r] xor p[l−1]`, so the task is to find the maximum xor of two prefix values. Insert the prefixes one by one into a binary trie keyed by their 30 bits, from the highest bit down. Before inserting `p[r]`, walk the trie and at every level move to the child with the opposite bit if it exists; this greedily maximises the high bits of `p[r] xor p[l−1]` over all earlier prefixes. The answer is the best value found.

## Complexity Analysis

- **Time Complexity:** O(n · log C), with C = 10^9
- **Space Complexity:** O(n · log C) for the trie

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const int BITS = 30;

struct BinaryTrie {
    vector<array<int, 2>> child;  // 0 means "no child" (the root is node 0)

    BinaryTrie() { child.push_back({0, 0}); }

    void insert(int value) {
        int node = 0;
        for (int b = BITS - 1; b >= 0; b--) {
            int bit = value >> b & 1;
            if (!child[node][bit]) {
                child[node][bit] = child.size();
                child.push_back({0, 0});
            }
            node = child[node][bit];
        }
    }

    // Largest value ^ stored over all stored numbers (trie must be non-empty).
    int maxXor(int value) const {
        int node = 0, result = 0;
        for (int b = BITS - 1; b >= 0; b--) {
            int bit = value >> b & 1;
            if (child[node][bit ^ 1]) {
                result |= 1 << b;
                node = child[node][bit ^ 1];
            } else {
                node = child[node][bit];
            }
        }
        return result;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    BinaryTrie trie;
    trie.child.reserve((size_t)(n + 1) * BITS + 1);
    trie.insert(0);  // empty prefix
    int prefix = 0, best = 0;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        prefix ^= x;
        best = max(best, trie.maxXor(prefix));
        trie.insert(prefix);
    }
    cout << best << '\n';
}
```
