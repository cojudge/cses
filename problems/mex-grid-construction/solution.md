## Approach

Simulating the rule directly is fast enough for n ≤ 100, but there is a neat closed form: the value at row i, column j (both from 0) is i XOR j. This is the classic result for the game of Nim with two piles, where each position's value is the mex of the values reachable along its row and column.

## Complexity Analysis

- **Time Complexity:** O(n²)
- **Space Complexity:** O(n²) for the output

## Implementation

```python
def main():
    n = int(input())
    print('\n'.join(' '.join(str(i ^ j) for j in range(n)) for i in range(n)))

main()
```
