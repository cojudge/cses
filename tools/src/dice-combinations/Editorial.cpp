#include <bits/stdc++.h>
using namespace std;

int main() {
    const int MOD = 1'000'000'007;
    int n;
    cin >> n;
    vector<int> ways(n + 1, 0);
    ways[0] = 1;  // the empty sequence
    for (int sum = 1; sum <= n; sum++) {
        for (int die = 1; die <= 6 && die <= sum; die++) {
            ways[sum] = (ways[sum] + ways[sum - die]) % MOD;
        }
    }
    cout << ways[n] << '\n';
}
