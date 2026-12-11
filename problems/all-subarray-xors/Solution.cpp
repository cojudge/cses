#include <bits/stdc++.h>
using namespace std;

const int LOG = 20;
const int SIZE = 1 << LOG;  // every prefix xor is below 2^20

// In-place Walsh-Hadamard transform for xor convolution.
void walshHadamard(vector<long long>& a, bool inverse) {
    for (int half = 1; half < SIZE; half <<= 1)
        for (int start = 0; start < SIZE; start += 2 * half)
            for (int i = start; i < start + half; i++) {
                long long u = a[i], v = a[i + half];
                a[i] = u + v;
                a[i + half] = u - v;
            }
    if (inverse)
        for (auto& x : a) x /= SIZE;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<long long> count(SIZE, 0);
    int prefix = 0;
    count[0] = 1;  // empty prefix
    bool repeatedPrefix = false;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        prefix ^= x;
        if (++count[prefix] >= 2) repeatedPrefix = true;
    }

    // pairs[w] = number of ordered prefix pairs (u, v) with u ^ v == w
    walshHadamard(count, false);
    for (auto& x : count) x *= x;
    walshHadamard(count, true);

    vector<int> values;
    if (repeatedPrefix) values.push_back(0);  // pairs[0] always counts u with itself
    for (int w = 1; w < SIZE; w++)
        if (count[w] > 0) values.push_back(w);

    string out = to_string(values.size()) + "\n";
    for (size_t i = 0; i < values.size(); i++) {
        if (i) out += ' ';
        out += to_string(values[i]);
    }
    out += '\n';
    cout << out;
}
