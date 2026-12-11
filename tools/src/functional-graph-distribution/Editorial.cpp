#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1'000'000'007LL;

long long power(long long base, long long exp) {
    long long result = 1;
    base %= MOD;
    while (exp > 0) {
        if (exp & 1) result = result * base % MOD;
        base = base * base % MOD;
        exp >>= 1;
    }
    return result;
}

int main() {
    int n;
    cin >> n;

    // binomial[j] = C(n, j), built incrementally with modular inverses
    vector<long long> binomial(n + 1);
    binomial[0] = 1;
    for (int j = 1; j <= n; j++) binomial[j] = binomial[j - 1] * (n - j + 1) % MOD * power(j, MOD - 2) % MOD;

    // powersOfN[e] = n^e
    vector<long long> powersOfN(n + 1, 1);
    for (int e = 1; e <= n; e++) powersOfN[e] = powersOfN[e - 1] * n % MOD;

    vector<long long> answer(n + 1, 0);
    vector<long long> stirling(n + 2, 0), nextRow(n + 2, 0);  // c(j, k) for the current j
    stirling[0] = 1;                                         // c(0, 0)
    for (int cycleNodes = 1; cycleNodes <= n; cycleNodes++) {
        fill(nextRow.begin(), nextRow.end(), 0);
        for (int k = 1; k <= cycleNodes; k++)
            nextRow[k] = (stirling[k - 1] + (long long)(cycleNodes - 1) * stirling[k]) % MOD;
        swap(stirling, nextRow);

        // forests on n nodes rooted at the chosen cycle nodes (generalised Cayley formula)
        long long forests = binomial[cycleNodes];
        if (cycleNodes < n) forests = forests * cycleNodes % MOD * powersOfN[n - cycleNodes - 1] % MOD;

        for (int k = 1; k <= cycleNodes; k++) answer[k] = (answer[k] + stirling[k] * forests) % MOD;
    }

    string out;
    for (int k = 1; k <= n; k++) out += to_string(answer[k]) + '\n';
    cout << out;
}
