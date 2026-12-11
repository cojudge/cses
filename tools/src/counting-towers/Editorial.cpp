#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int MOD = 1'000'000'007;
    const int MAX_N = 1'000'000;

    // wide[i]: top row is one block over both columns; split[i]: two separate blocks
    vector<long long> wide(MAX_N + 1), split(MAX_N + 1);
    wide[1] = split[1] = 1;
    for (int i = 1; i < MAX_N; i++) {
        wide[i + 1] = (2 * wide[i] + split[i]) % MOD;
        split[i + 1] = (wide[i] + 4 * split[i]) % MOD;
    }

    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        cout << (wide[n] + split[n]) % MOD << '\n';
    }
}
