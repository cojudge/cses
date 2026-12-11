#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> queries(n);
    int maxX = 0;
    for (int i = 0; i < n; ++i) {
        cin >> queries[i];
        maxX = max(maxX, queries[i]);
    }

    // divisorCount[v] = number of divisors of v. For every candidate
    // divisor d, add one to each of its multiples.
    vector<int> divisorCount(maxX + 1, 0);
    for (int d = 1; d <= maxX; ++d) {
        for (int multiple = d; multiple <= maxX; multiple += d) {
            ++divisorCount[multiple];
        }
    }

    for (int x : queries) {
        cout << divisorCount[x] << '\n';
    }
    return 0;
}
