## Approach

In a Prüfer code, a node's degree in the tree is one plus its number of occurrences in the code. Decoding replays the construction backwards: maintain the set of current leaves (nodes of remaining degree 1) in a min-heap, repeatedly take the smallest leaf, connect it to the next code value, decrement both degrees, and insert the neighbor if it becomes a leaf. After consuming the whole code, the two remaining leaves are joined by the final edge. Choosing the *smallest* leaf at every step is essential — any other leaf order generally reconstructs a different tree.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> code(max(n - 2, 0));
    vector<int> degree(n + 1, 1);
    for (int i = 0; i < (int)code.size(); i++) {
        cin >> code[i];
        degree[code[i]]++;
    }

    // A node's degree in the tree is 1 plus its occurrences in the code.
    // Decoding reverses the construction: repeatedly remove the smallest
    // current leaf, connect it to the next code value, and update degrees
    // (a min-heap holds the current leaves).
    priority_queue<int, vector<int>, greater<int>> leaves;
    for (int i = 1; i <= n; i++) {
        if (degree[i] == 1) leaves.push(i);
    }
    for (int c : code) {
        int leaf = leaves.top();
        leaves.pop();
        cout << leaf << ' ' << c << '\n';
        degree[leaf]--;
        if (--degree[c] == 1) leaves.push(c);
    }
    int a = leaves.top();
    leaves.pop();
    int b = leaves.top();
    cout << a << ' ' << b << '\n';
}
```
