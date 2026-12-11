## Approach

Each trailing zero needs a factor 10 = 2 · 5, and n! has far more factors of 2 than of 5, so count the factors of 5: ⌊n/5⌋ numbers contribute one, ⌊n/25⌋ contribute a second, ⌊n/125⌋ a third, and so on.

## Complexity Analysis

- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)

## Implementation

```python
def main():
    n = int(input())
    count = 0
    p = 5
    while p <= n:
        count += n // p
        p *= 5
    print(count)

main()
```
