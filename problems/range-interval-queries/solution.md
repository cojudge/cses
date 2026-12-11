## Approach

Write each answer as `F(b) − F(a − 1)`, where `F(p)` is the number of positions `i ≤ p` with `c ≤ x[i] ≤ d`. All these `F` evaluations can be answered offline: sort them by `p` and sweep `p` from left to right, inserting `x[p]` into a Fenwick tree indexed by compressed value. `F(p)` is then the number of inserted values whose rank lies in the compressed range of `[c, d]`, which is two prefix queries. Query bounds `c` and `d` need not occur in the array, so map them with `lower_bound` and `upper_bound`. A merge sort tree answers the queries online in O(log² n) as an alternative.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n + q)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> x(n + 1);
    for (int i = 1; i <= n; i++) cin >> x[i];
    vector<int> values(x.begin() + 1, x.end());
    sort(values.begin(), values.end());
    values.erase(unique(values.begin(), values.end()), values.end());
    int m = values.size();

    // answer = F(b) - F(a-1), F(p) = #{i <= p : c <= x[i] <= d}. Collect all (p, sign, query).
    struct Event { int pos, sign, id; };
    vector<Event> events;
    vector<int> lowRank(q), highRank(q);  // compressed range [lowRank, highRank) of allowed values
    for (int i = 0; i < q; i++) {
        int a, b, c, d;
        cin >> a >> b >> c >> d;
        lowRank[i] = lower_bound(values.begin(), values.end(), c) - values.begin();
        highRank[i] = upper_bound(values.begin(), values.end(), d) - values.begin();
        events.push_back({b, +1, i});
        if (a > 1) events.push_back({a - 1, -1, i});
    }
    sort(events.begin(), events.end(), [](const Event &l, const Event &r) { return l.pos < r.pos; });

    vector<int> fenwick(m + 1, 0);
    auto add = [&](int i) { for (i++; i <= m; i += i & -i) fenwick[i]++; };
    auto countBelow = [&](int i) {  // number of inserted values with rank < i
        int s = 0;
        for (; i > 0; i -= i & -i) s += fenwick[i];
        return s;
    };

    vector<long long> answer(q, 0);
    int inserted = 0;
    for (const Event &e : events) {
        while (inserted < e.pos) {  // insert x[1..pos]
            inserted++;
            add(lower_bound(values.begin(), values.end(), x[inserted]) - values.begin());
        }
        answer[e.id] += e.sign * (countBelow(highRank[e.id]) - countBelow(lowRank[e.id]));
    }
    for (long long v : answer) cout << v << '\n';
}
```
