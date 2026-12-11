## Approach

Model each arrangement as a permutation of `0..8` and run a breadth-first search from the sorted arrangement over the `9! = 362880` states, where each move swaps the contents of two side-adjacent cells (12 possible swaps). BFS layers give the minimum number of swaps to reach every state. States are stored compactly by their factorial rank (Lehmer code), computed from a bitmask of unused values, and queued packed into a 64-bit integer (four bits per cell). The answer for the input grid is its BFS distance from the sorted state.

## Complexity Analysis

- **Time Complexity:** O(9! · 12 · 9) for the BFS expansion with rank computations
- **Space Complexity:** O(9!) for the distance table and queue

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

array<int, 10> fact = {1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880};

// Factorial rank of a permutation of 0..8.
int perm_rank(const array<int, 9>& a) {
    int avail = (1 << 9) - 1;
    int rank = 0;
    for (int i = 0; i < 9; ++i) {
        int v = a[i];
        rank += __builtin_popcount((unsigned)(avail & ((1 << v) - 1))) * fact[8 - i];
        avail &= ~(1 << v);
    }
    return rank;
}

unsigned long long pack_state(const array<int, 9>& a) {
    unsigned long long packed = 0;
    for (int i = 0; i < 9; ++i) packed |= (unsigned long long)a[i] << (4 * i);
    return packed;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    array<int, 9> start{};
    for (int i = 0; i < 9; ++i) {
        int v;
        cin >> v;
        start[i] = v - 1;
    }

    // Adjacent cell pairs on the 3x3 grid.
    vector<pair<int, int>> edges;
    for (int r = 0; r < 3; ++r)
        for (int c = 0; c < 3; ++c) {
            int id = r * 3 + c;
            if (c + 1 < 3) edges.push_back({id, id + 1});
            if (r + 1 < 3) edges.push_back({id, id + 3});
        }

    // BFS from the sorted grid over all 9! permutations, indexed by
    // factorial rank.
    vector<int> dist(fact[9], -1);
    vector<unsigned long long> queue(fact[9]);
    array<int, 9> target = {0, 1, 2, 3, 4, 5, 6, 7, 8};
    int head = 0, tail = 0;
    dist[0] = 0;
    queue[tail++] = pack_state(target);
    array<int, 9> digits{};
    while (head < tail) {
        unsigned long long packed = queue[head++];
        for (int i = 0; i < 9; ++i) digits[i] = (int)((packed >> (4 * i)) & 15u);
        int d = dist[perm_rank(digits)];
        for (auto [u, v] : edges) {
            swap(digits[u], digits[v]);
            int nr = perm_rank(digits);
            if (dist[nr] == -1) {
                dist[nr] = d + 1;
                queue[tail++] = pack_state(digits);
            }
            swap(digits[u], digits[v]);
        }
    }

    cout << dist[perm_rank(start)] << '\n';
    return 0;
}
```
