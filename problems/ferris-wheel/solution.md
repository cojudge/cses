## Approach

Sort the weights. The heaviest remaining child must ride in some gondola, and the best partner for them is the lightest remaining child: if even that pair is too heavy, nobody can join them. So repeatedly take the heaviest child, add the lightest one if the pair fits, and count a gondola. This two-pointer greedy is optimal by an exchange argument.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, limit = int(data[0]), int(data[1])
    weights = sorted(map(int, data[2:2 + n]))

    gondolas = 0
    light, heavy = 0, n - 1
    while light <= heavy:
        # The heaviest remaining child always rides; the lightest joins if they fit.
        if light < heavy and weights[light] + weights[heavy] <= limit:
            light += 1
        heavy -= 1
        gondolas += 1
    print(gondolas)


main()
```
