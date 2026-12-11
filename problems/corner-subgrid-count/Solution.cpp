#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    int words = (n + 63) / 64;
    vector<vector<unsigned long long>> bits(n, vector<unsigned long long>(words, 0ULL));
    string row;
    for (int i = 0; i < n; i++) {
        cin >> row;
        for (int c = 0; c < n; c++) {
            if (row[c] == '1') bits[i][c >> 6] |= 1ULL << (c & 63);
        }
    }

    // For a fixed pair of rows, every pair of columns that are black in
    // both rows is a beautiful subgrid: c common black cells give
    // c * (c - 1) / 2 subgrids with these two rows. Rows are bitsets, so
    // a pair costs n / 64 AND/popcount operations.
    long long answer = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            long long common = 0;
            for (int w = 0; w < words; w++) {
                common += __builtin_popcountll(bits[i][w] & bits[j][w]);
            }
            answer += common * (common - 1) / 2;
        }
    }
    cout << answer << '\n';
}
