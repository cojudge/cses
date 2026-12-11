## Approach

Generalise Dijkstra: let each city be popped from the priority queue up to `k` times instead of once. Because prices are positive, the `j`-th time a city is popped its key is the price of its `j`-th cheapest route (each cheapest route to a city extends one of the `k` cheapest routes to its predecessor). Ignore pops of cities that were already popped `k` times, and stop once city `n` has been popped `k` times; the keys of those pops are the answer. Equal prices from different routes are separate queue entries, so they are counted separately as required.

## Complexity Analysis

- **Time Complexity:** O(k·m·log(k·m))
- **Space Complexity:** O(k·m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<pair<int, long long>>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        long long c;
        cin >> a >> b >> c;
        adj[a].push_back({b, c});
    }

    // timesPopped[v] = how many of v's cheapest routes are already known.
    vector<int> timesPopped(n + 1, 0);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;
    pq.push({0, 1});
    vector<long long> answer;
    while (!pq.empty() && (int)answer.size() < k) {
        auto [price, city] = pq.top();
        pq.pop();
        if (timesPopped[city] == k) continue;  // the k cheapest routes to city are known
        timesPopped[city]++;
        if (city == n) answer.push_back(price);
        for (auto [next, cost] : adj[city])
            if (timesPopped[next] < k) pq.push({price + cost, next});
    }
    for (int i = 0; i < k; i++) cout << answer[i] << (i + 1 == k ? '\n' : ' ');
}
```
