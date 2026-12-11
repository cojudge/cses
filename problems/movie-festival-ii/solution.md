## Approach

Sort movies by end time and handle them greedily, as in the single-viewer problem. Keep a multiset of the times at which the `k` members become free. For a movie `[start, end]`, pick the member who became free latest but not after `start` (`upper_bound(start)` minus one): they are the least useful for any later movie, so using them wastes nothing. If no member is free by `start`, skip the movie. Choosing the member who was free the longest (a min-heap) is a common but wrong greedy.

## Complexity Analysis

- **Time Complexity:** O(n log n + k log k)
- **Space Complexity:** O(n + k)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<pair<int, int>> movies(n);             // (end, start)
    for (auto& [end, start] : movies) cin >> start >> end;
    sort(movies.begin(), movies.end());

    // Multiset with the time at which each member becomes free (all free at time 0).
    multiset<int> freeAt;
    for (int i = 0; i < k; i++) freeAt.insert(0);

    int watched = 0;
    for (auto [end, start] : movies) {
        auto it = freeAt.upper_bound(start);      // first member still busy at `start`
        if (it == freeAt.begin()) continue;       // everybody is busy: skip this movie
        --it;                                     // the member free the latest, but not after `start`
        freeAt.erase(it);
        freeAt.insert(end);
        watched++;
    }
    cout << watched << '\n';
    return 0;
}
```
