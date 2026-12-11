#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    int size = 1;
    while (size < n) size *= 2;
    vector<int> subsetXor(size, 0);
    for (int i = 0; i < n; i++) cin >> subsetXor[i];

    // After processing all bits, subsetXor[j] = xor of a[i] over all i that are subsets of j.
    for (int bit = 1; bit < size; bit <<= 1)
        for (int mask = 0; mask < size; mask++)
            if (mask & bit) subsetXor[mask] ^= subsetXor[mask ^ bit];

    // Row j (from the bottom) starts with xor of a[i] where C(j, i) is odd, i.e. i ⊆ j.
    string out;
    for (int j = 0; j < n; j++) {
        if (j) out += ' ';
        out += to_string(subsetXor[j]);
    }
    out += '\n';
    cout << out;
}
