## Approach

Represent the string as an implicit treap (a randomized balanced binary tree keyed by inorder position, with subtree sizes stored at each node), so splitting by position and merging sequences take logarithmic expected time. Cutting `[a, b]` and appending it at the end is two splits — at `a - 1` and at `b` — producing a prefix, the cut segment, and a suffix, followed by the merges `prefix + suffix` and then `+ segment`. An inorder traversal at the end prints the final string. Rebuilding the string after every operation would be quadratic, since up to 2·10^5 operations can each move a segment of length 2·10^5.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n) expected
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Implicit treap over the string positions, stored in arrays with node 0
// as the null sentinel. Inorder traversal is the current string; subtree
// sizes give split points by position.
struct ImplicitTreap {
    struct Node {
        char ch = 0;
        int pr = 0;
        int l = 0, r = 0;
        int sz = 1;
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
    int merge(int a, int b) {
        if (a == 0) return b;
        if (b == 0) return a;
        if (t[a].pr < t[b].pr) {
            t[a].r = merge(t[a].r, b);
            return upd(a);
        } else {
            t[b].l = merge(a, t[b].l);
            return upd(b);
        }
    }
    // Split the first k nodes of v into {l, r}.
    pair<int, int> split(int v, int k) {
        if (v == 0) return {0, 0};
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
    // Cut [a, b] (1-indexed) and append it at the end.
    void cutAppend(int a, int b) {
        auto p1 = split(root_, a - 1);
        auto p2 = split(p1.second, b - a + 1);
        root_ = merge(merge(p1.first, p2.second), p2.first);
    }
    string toString() const {
        string out;
        out.reserve(t.size() - 1);
        vector<int> stack;
        int cur = root_;
        while (cur != 0 || !stack.empty()) {
            while (cur != 0) {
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
        treap.cutAppend(a, b);
    }
    cout << treap.toString() << '\n';
}
```
