## Approach

Represent the string as an implicit treap (a randomized balanced binary tree keyed by inorder position, with subtree sizes and a lazy reverse flag at each node), so splitting by position and merging sequences take logarithmic expected time. Reversing `[a, b]` is two splits (at `a - 1` and at `b`), toggling the lazy flag on the middle treap, and merging the three pieces back; the flag swaps a subtree's children and propagates to them on descent (`push`), which is applied before recursing in both split and merge. An inorder traversal that pushes flags along the way prints the final string. Reversing substrings directly would cost the segment length per operation.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n) expected
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Implicit treap over the string positions, stored in arrays with node 0
// as the null sentinel. Inorder traversal is the current string; subtree
// sizes give split points by position, and a lazy flag reverses a whole
// subtree in O(1).
struct ImplicitTreap {
    struct Node {
        char ch = 0;
        int pr = 0;
        int l = 0, r = 0;
        int sz = 1;
        bool rev = false;
    };
    vector<Node> t;

    explicit ImplicitTreap(const string& s) {
        int n = (int)s.size();
        t.assign(n + 1, Node());
        mt19937 rng(1234567);
        int root = 0;
        for (int i = 1; i <= n; i++) {
            t[i].ch = s[i - 1];
            t[i].pr = (int)rng();
            t[i].sz = 1;
            root = merge(root, i);
        }
        root_ = root;
    }

    int sz(int v) const { return v == 0 ? 0 : t[v].sz; }
    int upd(int v) {
        if (v != 0) t[v].sz = 1 + sz(t[v].l) + sz(t[v].r);
        return v;
    }
    void push(int v) {
        if (v != 0 && t[v].rev) {
            swap(t[v].l, t[v].r);
            if (t[v].l != 0) t[t[v].l].rev ^= 1;
            if (t[v].r != 0) t[t[v].r].rev ^= 1;
            t[v].rev = false;
        }
    }
    int merge(int a, int b) {
        if (a == 0) return b;
        if (b == 0) return a;
        if (t[a].pr < t[b].pr) {
            push(a);
            t[a].r = merge(t[a].r, b);
            return upd(a);
        } else {
            push(b);
            t[b].l = merge(a, t[b].l);
            return upd(b);
        }
    }
    // Split the first k nodes of v into {l, r}.
    pair<int, int> split(int v, int k) {
        if (v == 0) return {0, 0};
        push(v);
        if (sz(t[v].l) >= k) {
            auto res = split(t[v].l, k);
            t[v].l = res.second;
            return {res.first, upd(v)};
        } else {
            auto res = split(t[v].r, k - sz(t[v].l) - 1);
            t[v].r = res.first;
            return {upd(v), res.second};
        }
    }
    // Reverse [a, b] (1-indexed) in place.
    void reverseRange(int a, int b) {
        auto p1 = split(root_, a - 1);
        auto p2 = split(p1.second, b - a + 1);
        if (p2.first != 0) t[p2.first].rev ^= 1;
        root_ = merge(merge(p1.first, p2.first), p2.second);
    }
    string toString() {
        string out;
        out.reserve(t.size() - 1);
        vector<int> stack;
        int cur = root_;
        while (cur != 0 || !stack.empty()) {
            while (cur != 0) {
                push(cur);
                stack.push_back(cur);
                cur = t[cur].l;
            }
            cur = stack.back();
            stack.pop_back();
            out.push_back(t[cur].ch);
            cur = t[cur].r;
        }
        return out;
    }

private:
    int root_ = 0;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    string s;
    cin >> s;
    ImplicitTreap treap(s);
    while (m--) {
        int a, b;
        cin >> a >> b;
        treap.reverseRange(a, b);
    }
    cout << treap.toString() << '\n';
}
```
