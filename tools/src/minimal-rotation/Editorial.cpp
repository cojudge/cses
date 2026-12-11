#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s;
    if (!(cin >> s)) return 0;
    int n = (int)s.size();
    string t = s + s;  // rotations are substrings of the doubled string

    // Booth's algorithm: i and j are the two surviving candidate starting
    // positions and k counts how far their rotations agree. When the
    // rotations at i and j differ after k equal characters, every start
    // in the losing block can be discarded at once, keeping this linear.
    int i = 0, j = 1, k = 0;
    while (i < n && j < n && k < n) {
        char a = t[i + k], b = t[j + k];
        if (a == b) {
            k++;
        } else if (a > b) {
            i = i + k + 1;
            if (i <= j) i = j + 1;
            k = 0;
        } else {
            j = j + k + 1;
            if (j <= i) j = i + 1;
            k = 0;
        }
    }
    int start = min(i, j);
    cout << t.substr(start, n) << '\n';
}
