#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<pair<int, long long>>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        long long c;
        cin >> a >> b >> c;
        adj[a].push_back({b, c});
    }

    // timesPopped[v] = how many of v's cheapest routes are already known.
    vector<int> timesPopped(n + 1, 0);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;
    pq.push({0, 1});
    vector<long long> answer;
    while (!pq.empty() && (int)answer.size() < k) {
        auto [price, city] = pq.top();
        pq.pop();
        if (timesPopped[city] == k) continue;  // the k cheapest routes to city are known
        timesPopped[city]++;
        if (city == n) answer.push_back(price);
        for (auto [next, cost] : adj[city])
            if (timesPopped[next] < k) pq.push({price + cost, next});
    }
    for (int i = 0; i < k; i++) cout << answer[i] << (i + 1 == k ? '\n' : ' ');
}
