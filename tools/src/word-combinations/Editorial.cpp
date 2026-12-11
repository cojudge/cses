#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1'000'000'007;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    int k;
    cin >> s >> k;
    int n = s.size();

    // Trie of all words (words longer than s can never match, so skip them).
    vector<array<int, 26>> child(1);
    child[0].fill(0);
    vector<bool> isWord(1, false);
    for (int i = 0; i < k; i++) {
        string w;
        cin >> w;
        if ((int)w.size() > n) continue;
        int node = 0;
        for (char ch : w) {
            int c = ch - 'a';
            if (!child[node][c]) {
                child[node][c] = child.size();
                child.emplace_back();
                child.back().fill(0);
                isWord.push_back(false);
            }
            node = child[node][c];
        }
        isWord[node] = true;
    }

    // ways[i] = number of ways to build s[0..i). From each reachable i, walk the trie along s.
    vector<long long> ways(n + 1, 0);
    ways[0] = 1;
    for (int i = 0; i < n; i++) {
        if (!ways[i]) continue;
        int node = 0;
        for (int j = i; j < n; j++) {
            node = child[node][s[j] - 'a'];
            if (!node) break;                         // no word continues with s[i..j]
            if (isWord[node]) ways[j + 1] = (ways[j + 1] + ways[i]) % MOD;
        }
    }
    cout << ways[n] << '\n';
}
