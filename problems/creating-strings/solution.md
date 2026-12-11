## Approach

With n ≤ 8 there are at most 8! = 40320 arrangements, so generate them all, remove duplicates with a set, and sort. (In C++, `std::next_permutation` on the sorted string produces exactly the distinct permutations in order.)

## Complexity Analysis

- **Time Complexity:** O(n! · n log(n!))
- **Space Complexity:** O(n! · n)

## Implementation

```python
from itertools import permutations

def main():
    s = input().strip()
    res = sorted(set(''.join(p) for p in permutations(s)))
    print(len(res))
    print('\n'.join(res))

main()
```
