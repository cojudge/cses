#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1'000'000'007LL;

int main() {
    int n;
    cin >> n;
    // eulerian[d] = number of permutations of the current size with d descents
    vector<long long> eulerian(n + 1, 0), next(n + 1, 0);
    eulerian[0] = 1;  // size 1
    for (int size = 2; size <= n; size++) {
        for (int d = 0; d < size; d++) {
            long long keep = (d + 1) * eulerian[d] % MOD;                  // insert into a descent or at the end
            long long add = d > 0 ? (size - d) * eulerian[d - 1] % MOD : 0; // insert into an ascent or at the front
            next[d] = (keep + add) % MOD;
        }
        swap(eulerian, next);
    }
    // k rounds  <=>  k - 1 descents of the inverse permutation
    string out;
    for (int k = 1; k <= n; k++) out += to_string(eulerian[k - 1]) + '\n';
    cout << out;
}
