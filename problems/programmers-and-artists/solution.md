## Approach

Sort the applicants by decreasing `x − y`. In an optimal selection the chosen programmers can be assumed to come from a prefix of this order and the chosen artists from the remaining suffix: if a programmer sat to the right of an artist, swapping their roles never decreases the total. So it suffices to evaluate every split point: the best `a` programming skills in the prefix and the best `b` artistic skills in the suffix, each maintained incrementally with a min-heap holding the currently kept top skills and their sum.

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting and the heap sweeps
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int a, b, n;
    if (!(cin >> a >> b >> n)) return 0;
    vector<pair<long long, long long>> people(n);
    for (int i = 0; i < n; ++i) cin >> people[i].first >> people[i].second;

    // Sort by decreasing (x - y). In an optimal selection, after
    // sorting, the chosen programmers can be taken from a prefix and
    // the chosen artists from the remaining suffix: swapping anyone
    // across the boundary never hurts. For each split we need the
    // sum of the a largest x on the left and the b largest y on the
    // right; both are maintained with a min-heap of the kept skills.
    sort(people.begin(), people.end(), [](const auto& p, const auto& q) {
        return p.first - p.second > q.first - q.second;
    });

    const long long NEG = (long long)-4e18;
    vector<long long> pref_prog(n + 1, NEG), suff_art(n + 1, NEG);
    if (a == 0) pref_prog[0] = 0;
    {
        priority_queue<long long, vector<long long>, greater<long long>> heap;
        long long sum = 0;
        for (int i = 0; i < n; ++i) {
            heap.push(people[i].first);
            sum += people[i].first;
            if ((int)heap.size() > a) {
                sum -= heap.top();
                heap.pop();
            }
            if ((int)heap.size() == a) pref_prog[i + 1] = sum;
        }
    }
    {
        priority_queue<long long, vector<long long>, greater<long long>> heap;
        long long sum = 0;
        if (b == 0) suff_art[n] = 0;
        for (int i = n - 1; i >= 0; --i) {
            heap.push(people[i].second);
            sum += people[i].second;
            if ((int)heap.size() > b) {
                sum -= heap.top();
                heap.pop();
            }
            if ((int)heap.size() == b) suff_art[i] = sum;
        }
    }

    long long answer = NEG;
    for (int split = 0; split <= n; ++split) {
        if (pref_prog[split] == NEG || suff_art[split] == NEG) continue;
        answer = max(answer, pref_prog[split] + suff_art[split]);
    }
    cout << answer << '\n';
    return 0;
}
```
