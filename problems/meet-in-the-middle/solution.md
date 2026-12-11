## Approach

Split the array into two halves of at most 20 elements each and enumerate all subset sums of both halves (at most about 10^6 sums per half, including 0 for the empty choice). Every subset of the whole array is the union of a subset of the left half and a subset of the right half, so it hits the target exactly when its two half-sums add to `x`. Sorting the right-half sums lets each left sum be matched with the number of right sums equal to its complement via binary search. The count can be as large as C(40, 20), about 1.4·10^11, so a 64-bit answer is used.

## Complexity Analysis

- **Time Complexity:** O(2^(n/2) · n)
- **Space Complexity:** O(2^(n/2))

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long x;
    if (!(cin >> n >> x)) return 0;
    vector<long long> t(n);
    for (auto& v : t) cin >> v;

    int n1 = n / 2;
    int n2 = n - n1;

    // Enumerate every subset sum of each half (at most 2^20 sums each).
    vector<long long> left{0}, right{0};
    for (int i = 0; i < n1; i++) {
        int cur = (int)left.size();
        for (int j = 0; j < cur; j++) left.push_back(left[j] + t[i]);
    }
    for (int i = 0; i < n2; i++) {
        int cur = (int)right.size();
        for (int j = 0; j < cur; j++) right.push_back(right[j] + t[n1 + i]);
    }
    sort(right.begin(), right.end());

    // Every valid subset is a pair of one left sum and one right sum
    // adding to x; count matching complements in the sorted right half.
    long long answer = 0;
    for (long long s : left) {
        long long need = x - s;
        auto range = equal_range(right.begin(), right.end(), need);
        answer += range.second - range.first;
    }
    cout << answer << '\n';
}
```
