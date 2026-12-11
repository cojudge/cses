## Approach

Each of the n positions is independently 0 or 1, so there are 2^n bit strings. Compute it modulo 10^9 + 7 with fast modular exponentiation (Python's three-argument `pow`).

## Complexity Analysis

- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)

## Implementation

```python
def main():
    n = int(input())
    print(pow(2, n, 10**9 + 7))

main()
```
