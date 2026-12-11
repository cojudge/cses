#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, target;
    cin >> n >> target;
    vector<int> coins(n);
    for (int& c : coins) cin >> c;

    const int INF = INT_MAX / 2;
    vector<int> best(target + 1, INF);  // best[s] = fewest coins summing to s
    best[0] = 0;
    for (int sum = 1; sum <= target; sum++) {
        for (int c : coins) {
            if (c <= sum && best[sum - c] + 1 < best[sum]) {
                best[sum] = best[sum - c] + 1;
            }
        }
    }
    cout << (best[target] >= INF ? -1 : best[target]) << '\n';
}
