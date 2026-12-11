## Approach

Sort the desired sizes and the apartment sizes. Sweep both lists with two pointers. If the current apartment is too small for the current (smallest) applicant, no later applicant can use it either, so skip it. If it is too large, this applicant can never be satisfied by it or any bigger apartment, so skip the applicant. Otherwise match them: taking the smallest feasible apartment for the smallest applicant never hurts later matches.

## Complexity Analysis

- **Time Complexity:** O(n log n + m log m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    wanted = sorted(map(int, data[3:3 + n]))
    sizes = sorted(map(int, data[3 + n:3 + n + m]))

    matched = 0
    i = j = 0
    while i < n and j < m:
        if sizes[j] < wanted[i] - k:
            j += 1          # apartment too small for this and every later applicant
        elif sizes[j] > wanted[i] + k:
            i += 1          # applicant cannot be satisfied by this or any larger apartment
        else:
            matched += 1
            i += 1
            j += 1
    print(matched)


main()
```
