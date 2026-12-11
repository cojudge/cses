## Approach

On a k × k board there are k²(k²−1)/2 ways to place two knights. Two knights attack each other exactly when they occupy opposite corners of a 2×3 or 3×2 rectangle; each such rectangle contains 2 attacking pairs and there are 2(k−1)(k−2) rectangles, so subtract 4(k−1)(k−2).

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n) for the output

## Implementation

```python
def main():
    n = int(input())
    out = []
    for k in range(1, n + 1):
        sq = k * k
        out.append(sq * (sq - 1) // 2 - 4 * (k - 1) * (k - 2))
    print('\n'.join(map(str, out)))

main()
```
