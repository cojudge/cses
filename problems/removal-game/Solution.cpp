#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> x(n);
    long long total = 0;
    for (auto& v : x) {
        cin >> v;
        total += v;
    }

    // diff[l] = best (mine - opponent's) difference on x[l .. l + length - 1]
    vector<long long> diff(x);  // length 1
    for (int length = 2; length <= n; length++) {
        for (int l = 0; l + length <= n; l++) {
            int r = l + length - 1;
            // diff[l] currently holds [l, r-1]; diff[l+1] holds [l+1, r]
            diff[l] = max(x[l] - diff[l + 1], x[r] - diff[l]);
        }
    }
    cout << (total + diff[0]) / 2 << '\n';
}
