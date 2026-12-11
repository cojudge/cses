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
