## Approach

Maintain a stack of indices with strictly increasing values. For a new element, pop every stack entry whose value is greater than or equal to it: such an entry can never be the nearest strictly smaller element for this element or any later one, because the new element is closer and not larger. The stack top after popping, if any, is the answer; then push the current index. Popping only entries `>` instead of `>=` would wrongly accept equal values.

## Complexity Analysis

- **Time Complexity:** O(n) amortised
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    values = [int(v) for v in data[1:1 + n]]

    stack = []                      # indices whose values are strictly increasing
    answer = []
    for i, value in enumerate(values):
        while stack and values[stack[-1]] >= value:
            stack.pop()             # cannot be the nearest smaller value of this or any later element
        answer.append(stack[-1] + 1 if stack else 0)
        stack.append(i)
    print(' '.join(map(str, answer)))


main()
```
