#include <bits/stdc++.h>
using namespace std;

const long long NONE = LLONG_MAX;  // no walk
using Matrix = vector<vector<long long>>;

// (min, +) product: c[i][j] = min over t of a[i][t] + b[t][j].
Matrix minPlus(const Matrix &a, const Matrix &b) {
    int n = a.size();
    Matrix c(n, vector<long long>(n, NONE));
    for (int i = 0; i < n; i++)
        for (int t = 0; t < n; t++) {
            if (a[i][t] == NONE) continue;
            for (int j = 0; j < n; j++)
                if (b[t][j] != NONE) c[i][j] = min(c[i][j], a[i][t] + b[t][j]);
        }
    return c;
}

int main() {
    int n, m;
    long long k;
    cin >> n >> m >> k;
    Matrix weight(n, vector<long long>(n, NONE));
    for (int i = 0; i < m; i++) {
        int a, b;
        long long c;
        cin >> a >> b >> c;
        weight[a - 1][b - 1] = min(weight[a - 1][b - 1], c);
    }
    // Identity for (min, +): 0 on the diagonal (a walk with zero edges), NONE elsewhere.
    Matrix result(n, vector<long long>(n, NONE));
    for (int i = 0; i < n; i++) result[i][i] = 0;
    while (k > 0) {
        if (k & 1) result = minPlus(result, weight);
        weight = minPlus(weight, weight);
        k >>= 1;
    }
    cout << (result[0][n - 1] == NONE ? -1 : result[0][n - 1]) << '\n';
}
