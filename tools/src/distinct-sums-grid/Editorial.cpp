#include <bits/stdc++.h>
using namespace std;

int n;
vector<long long> rowSum, colSum;
vector<int> sumCount;   // how many rows/columns currently have each sum
long long collisions = 0;

void addSum(long long s) {
    if (sumCount[s]++ >= 1) collisions++;
}
void removeSum(long long s) {
    if (--sumCount[s] >= 1) collisions--;
}
void changeSum(long long& s, long long delta) {
    removeSum(s);
    s += delta;
    addSum(s);
}

// Moving `delta` from cell b to cell a (as a swap does) changes these four sums.
void applySwapEffect(int ai, int aj, int bi, int bj, long long delta) {
    if (ai != bi) { changeSum(rowSum[ai], delta); changeSum(rowSum[bi], -delta); }
    if (aj != bj) { changeSum(colSum[aj], delta); changeSum(colSum[bj], -delta); }
}

int main() {
    cin >> n;
    if (n <= 3) {  // checked exhaustively: no valid grid exists
        cout << "IMPOSSIBLE\n";
        return 0;
    }

    // Write 1..1, 2..2, ..., n..n (n copies each) along the anti-diagonals.
    vector<vector<int>> grid(n, vector<int>(n));
    int written = 0;
    for (int diagonal = 0; diagonal <= 2 * n - 2; diagonal++)
        for (int i = max(0, diagonal - n + 1); i <= min(diagonal, n - 1); i++)
            grid[i][diagonal - i] = written++ / n + 1;

    rowSum.assign(n, 0);
    colSum.assign(n, 0);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
            rowSum[i] += grid[i][j];
            colSum[j] += grid[i][j];
        }
    sumCount.assign(n * n + 1, 0);
    for (int i = 0; i < n; i++) {
        addSum(rowSum[i]);
        addSum(colSum[i]);
    }

    // Repair: try random swaps, keep those that do not create more equal sums.
    // Fixed-seed xorshift generator (deterministic output).
    unsigned long long state = 88172645463325252ULL;
    auto rng = [&]() {
        state ^= state << 7;
        state ^= state >> 9;
        return state;
    };
    while (collisions > 0) {
        int a = rng() % (n * n);
        int b = rng() % (n * n);
        int ai = a / n, aj = a % n, bi = b / n, bj = b % n;
        long long delta = grid[bi][bj] - grid[ai][aj];
        if (delta == 0) continue;
        long long before = collisions;
        applySwapEffect(ai, aj, bi, bj, delta);
        if (collisions <= before)
            swap(grid[ai][aj], grid[bi][bj]);
        else
            applySwapEffect(ai, aj, bi, bj, -delta);  // undo
    }

    string out;
    out.reserve((size_t)n * n * 4);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (j) out += ' ';
            out += to_string(grid[i][j]);
        }
        out += '\n';
    }
    cout << out;
}
