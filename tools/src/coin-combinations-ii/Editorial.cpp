#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int MOD = 1'000'000'007;
    int n, target;
    cin >> n >> target;
    vector<int> coins(n);
    for (int& c : coins) cin >> c;

    vector<int> ways(target + 1, 0);
    ways[0] = 1;
    for (int c : coins) {  // coins outside: each multiset counted once
        for (int sum = c; sum <= target; sum++) {
            ways[sum] += ways[sum - c];
            if (ways[sum] >= MOD) ways[sum] -= MOD;
        }
    }
    cout << ways[target] << '\n';
}
