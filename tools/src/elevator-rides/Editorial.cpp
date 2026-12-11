#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long capacity;
    cin >> n >> capacity;
    vector<long long> weight(n);
    for (auto& w : weight) cin >> w;

    // best[mask] = (rides used, weight in the last ride), minimised lexicographically
    vector<pair<int, long long>> best(1 << n, {INT_MAX, LLONG_MAX});
    best[0] = {1, 0};  // one empty ride is open
    for (int mask = 1; mask < (1 << n); mask++) {
        for (int person = 0; person < n; person++) {
            if (!(mask >> person & 1)) continue;
            auto [rides, load] = best[mask ^ (1 << person)];
            pair<int, long long> option;
            if (load + weight[person] <= capacity)
                option = {rides, load + weight[person]};  // fits into the open ride
            else
                option = {rides + 1, weight[person]};     // start a new ride
            best[mask] = min(best[mask], option);
        }
    }
    cout << best[(1 << n) - 1].first << '\n';
}
