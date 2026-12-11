## Approach

Print all even numbers in increasing order, then all odd numbers. Inside each half neighbours differ by 2, and at the junction the largest even number meets 1, which differs by at least 3 once n ≥ 4. For n = 1 the answer is just `1`; for n = 2 and n = 3 every arrangement has two consecutive numbers side by side, so print `NO SOLUTION`.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
def main():
    n = int(input())
    if n in (2, 3):
        print("NO SOLUTION")
        return
    print(' '.join(map(str, list(range(2, n + 1, 2)) + list(range(1, n + 1, 2)))))

main()
```
