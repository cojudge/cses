#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<int>> predecessors(n + 1);
    vector<int> outRemaining(n + 1, 0);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;  // a before b
        predecessors[b].push_back(a);
        outRemaining[a]++;
    }

    // Build the schedule backwards. A course with no remaining
    // successors can be placed last among the undecided courses;
    // always placing the largest such course last keeps the positions
    // of courses 1, 2, ... as small as possible (a max-heap version of
    // Kahn's algorithm on the reversed graph).
    priority_queue<int> sinks;
    for (int i = 1; i <= n; i++) {
        if (outRemaining[i] == 0) sinks.push(i);
    }
    vector<int> answer(n);
    int pos = n - 1;
    while (!sinks.empty()) {
        int u = sinks.top();
        sinks.pop();
        answer[pos--] = u;
        for (int p : predecessors[u]) {
            if (--outRemaining[p] == 0) sinks.push(p);
        }
    }

    for (int i = 0; i < n; i++) {
        if (i > 0) cout << ' ';
        cout << answer[i];
    }
    cout << '\n';
}
