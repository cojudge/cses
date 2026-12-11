## Approach

Simulate the process exactly as described, collecting every value of `n` until it reaches 1, and print them in one line. Python integers never overflow, but in fixed-width languages note that values exceed 2^31 (starting from 113383, for example), so a 64-bit type is needed.

## Complexity Analysis

- **Time Complexity:** O(L), where L is the length of the sequence (a few hundred steps for n ≤ 10^6)
- **Space Complexity:** O(L)

## Implementation

```python
def main():
    n = int(input())
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    print(' '.join(map(str, seq)))

main()
```
