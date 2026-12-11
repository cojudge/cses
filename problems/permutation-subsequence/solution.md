## Approach

Record the position of every value in the second array. Reading the common values in the order of the first array produces a sequence of positions in the second array, and a common subsequence is exactly a set of values increasing in both orders — an increasing subsequence of that position sequence. A longest such subsequence is found in O(n log n) with patience sorting, keeping parent links to reconstruct one example.

## Complexity Analysis

- **Time Complexity:** O(n log n) for building the position sequence and computing its longest increasing subsequence
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<int> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    vector<int> pos_in_b(max(n, m) + 1, -1);
    for (int i = 0; i < m; ++i) {
        int v;
        cin >> v;
        pos_in_b[v] = i;
    }

    // Common values in a-order, together with their positions in b.
    // A common subsequence is precisely a set of values increasing
    // in both orders, i.e. an increasing subsequence of positions.
    vector<int> values;
    vector<int> seq;
    for (int v : a) {
        if (v <= m && pos_in_b[v] != -1) {
            values.push_back(v);
            seq.push_back(pos_in_b[v]);
        }
    }
    int len = (int)seq.size();

    // Longest strictly increasing subsequence via patience sorting,
    // keeping parent links so one optimal subsequence can be rebuilt.
    vector<int> tails;
    vector<int> parent(len, -1);
    vector<int> tail_index(len, -1);
    for (int i = 0; i < len; ++i) {
        int lo = lower_bound(tails.begin(), tails.end(), seq[i]) - tails.begin();
        if (lo > 0) parent[i] = tail_index[lo - 1];
        if (lo == (int)tails.size()) {
            tails.push_back(seq[i]);
            tail_index[lo] = i;
        } else {
            tails[lo] = seq[i];
            tail_index[lo] = i;
        }
    }

    vector<int> answer;
    if (!tails.empty()) {
        int cur = tail_index[(int)tails.size() - 1];
        while (cur != -1) {
            answer.push_back(values[cur]);
            cur = parent[cur];
        }
        reverse(answer.begin(), answer.end());
    }

    cout << answer.size() << '\n';
    for (size_t i = 0; i < answer.size(); ++i) {
        if (i) cout << ' ';
        cout << answer[i];
    }
    cout << '\n';
    return 0;
}
```
