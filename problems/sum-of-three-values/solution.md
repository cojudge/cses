## Approach

Sort the values together with their original positions. For every smallest element `i`, search the remaining suffix for two values summing to `x - a[i]` with two pointers: move the left pointer up when the sum is too small and the right pointer down when it is too large. Because the three indices in sorted order are distinct, the positions are automatically different. Print the stored original positions, not the sorted indices.

## Complexity Analysis

- **Time Complexity:** O(n^2)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long target;
    cin >> n >> target;
    vector<pair<long long, int>> items(n);        // (value, original 1-based position)
    for (int i = 0; i < n; i++) {
        cin >> items[i].first;
        items[i].second = i + 1;
    }
    sort(items.begin(), items.end());

    // Fix the smallest element, then find the other two with two pointers.
    for (int i = 0; i + 2 < n; i++) {
        int left = i + 1, right = n - 1;
        while (left < right) {
            long long sum = items[i].first + items[left].first + items[right].first;
            if (sum == target) {
                cout << items[i].second << ' ' << items[left].second << ' ' << items[right].second << '\n';
                return 0;
            }
            if (sum < target) left++; else right--;
        }
    }
    cout << "IMPOSSIBLE\n";
    return 0;
}
```
