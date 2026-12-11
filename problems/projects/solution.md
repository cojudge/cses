## Approach

This is weighted interval scheduling. Sort the projects by their last day and let `best[i]` be the largest reward you can collect using only the first `i` projects in that order. For project `i` there are two choices: skip it (`best[i−1]`), or take it. If you take it, the other chosen projects must all end strictly before its first day. The sorted end days are monotone, so a binary search finds how many projects `j` satisfy this, and taking project `i` gives `best[j] + p[i]`. The days are shared resources, so "strictly before" matters: two projects that meet on the same day conflict. Totals reach `2·10^14`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from bisect import bisect_left


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    projects = sorted(zip(data[1::3], data[2::3], data[3::3]), key=lambda pr: pr[1])
    end_days = [end for _, end, _ in projects]

    # best[i] = maximum reward using only the first i projects (sorted by end day)
    best = [0] * (n + 1)
    for i, (start, end, reward) in enumerate(projects):
        compatible = bisect_left(end_days, start)  # projects ending strictly before `start`
        best[i + 1] = max(best[i], best[compatible] + reward)

    sys.stdout.write(f'{best[n]}\n')


main()
```
