#include <bits/stdc++.h>
using namespace std;

const int MOD = 1'000'000'007;
int n;
vector<vector<int>> nextMasks;  // nextMasks[in] = outgoing masks reachable from incoming mask `in`

// Fill the current column row by row. `in` marks cells already covered from the left,
// `out` collects cells of the next column covered by horizontal dominoes.
void fillColumn(int start, int row, int in, int out) {
    if (row == n) {
        nextMasks[start].push_back(out);
        return;
    }
    if (in >> row & 1) {                 // already covered
        fillColumn(start, row + 1, in, out);
        return;
    }
    fillColumn(start, row + 1, in, out | (1 << row));          // horizontal domino
    if (row + 1 < n && !(in >> (row + 1) & 1))
        fillColumn(start, row + 2, in, out);                   // vertical domino
}

int main() {
    int m;
    cin >> n >> m;
    nextMasks.assign(1 << n, {});
    for (int mask = 0; mask < (1 << n); mask++) fillColumn(mask, 0, mask, 0);

    vector<long long> ways(1 << n, 0), nextWays(1 << n);
    ways[0] = 1;
    for (int column = 0; column < m; column++) {
        fill(nextWays.begin(), nextWays.end(), 0);
        for (int mask = 0; mask < (1 << n); mask++) {
            if (ways[mask] == 0) continue;
            for (int out : nextMasks[mask]) nextWays[out] = (nextWays[out] + ways[mask]) % MOD;
        }
        swap(ways, nextWays);
    }
    cout << ways[0] << '\n';
}
