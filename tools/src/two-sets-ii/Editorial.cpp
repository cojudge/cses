#include <bits/stdc++.h>
using namespace std;

int main() {
    const int MOD = 1'000'000'007;
    int n;
    cin >> n;
    long long total = 1LL * n * (n + 1) / 2;
    if (total % 2 == 1) {
        cout << 0 << '\n';
        return 0;
    }
    int target = total / 2;

    // subsets of {1..n-1} with sum `target`; n itself always goes to the other set
    vector<int> ways(target + 1, 0);
    ways[0] = 1;
    for (int value = 1; value < n; value++) {
        for (int sum = target; sum >= value; sum--) {
            ways[sum] += ways[sum - value];
            if (ways[sum] >= MOD) ways[sum] -= MOD;
        }
    }
    cout << ways[target] << '\n';
}
