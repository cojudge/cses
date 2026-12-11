## Approach

Split the chosen subset into its positive and negative parts. The negative part, by complementation within the set of all negative elements, contributes `negTotal` plus a subset sum of the absolute values, so both sides reduce to generating the smallest subset sums of a nonnegative sorted array. Those are generated in order by a priority queue over states `(sum, last taken index)`: successors either append the next element or swap the last taken element for the next one, visiting every subset exactly once. The `k` smallest combined sums are then produced by a second heap over index pairs of the two sorted streams.

## Complexity Analysis

- **Time Complexity:** O(n log n + k log k) for sorting and generating/merging the first k sums
- **Space Complexity:** O(n + k)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// k smallest subset sums (including 0) of a nonnegative sorted array.
// States are (sum, last taken index); the successors of a state add
// the next element or replace the last taken element by the next one.
// Every subset appears exactly once, in increasing sum order.
vector<long long> smallest_subset_sums(const vector<long long>& a, int k) {
    int n = (int)a.size();
    vector<long long> res(k, 0);
    res[0] = 0;
    int produced = 1;
    if (n == 0) return {0};
    using Node = pair<long long, int>; // (sum, last index)
    priority_queue<Node, vector<Node>, greater<Node>> pq;
    pq.push({a[0], 0});
    while (produced < k && !pq.empty()) {
        auto [s, idx] = pq.top();
        pq.pop();
        res[produced++] = s;
        if (idx + 1 < n) {
            pq.push({s + a[idx + 1], idx + 1});
            pq.push({s - a[idx] + a[idx + 1], idx + 1});
        }
    }
    res.resize(produced);
    return res;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    if (!(cin >> n >> k)) return 0;
    vector<long long> positives, negAbs;
    long long negTotal = 0;
    for (int i = 0; i < n; ++i) {
        long long v;
        cin >> v;
        if (v < 0) {
            negTotal += v;
            negAbs.push_back(-v);
        } else {
            positives.push_back(v);
        }
    }
    sort(positives.begin(), positives.end());
    sort(negAbs.begin(), negAbs.end());

    // A subset sum splits into a positive part and a negative part.
    // Choosing negatives of absolute sum t contributes
    // negTotal + (totalAbs - t); by the complement bijection the
    // negative contributions in increasing order are negTotal plus
    // the subset sums of negAbs in increasing order. Combine the two
    // sorted streams into the k smallest pair sums with a heap:
    // from pair (i, j) generate (i+1, j) always and (i, j+1) only
    // from i == 0, so each pair appears exactly once.
    vector<long long> posSums = smallest_subset_sums(positives, k);
    vector<long long> negSums = smallest_subset_sums(negAbs, k);
    for (auto& s : negSums) s += negTotal;

    using Node = tuple<long long, int, int>;
    priority_queue<Node, vector<Node>, greater<Node>> pq;
    pq.push({posSums[0] + negSums[0], 0, 0});
    for (int produced = 0; produced < k; ++produced) {
        auto [s, i, j] = pq.top();
        pq.pop();
        if (produced) cout << ' ';
        cout << s;
        if (i + 1 < (int)posSums.size()) pq.push({posSums[i + 1] + negSums[j], i + 1, j});
        if (i == 0 && j + 1 < (int)negSums.size()) pq.push({posSums[i] + negSums[j + 1], i, j + 1});
    }
    cout << '\n';
    return 0;
}
```
