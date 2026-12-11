## Approach

Keep the unsold ticket prices in a sorted multiset. For a customer with limit `t`, find the first price greater than `t` (`upper_bound`); the ticket just before it is the most expensive affordable one. Print it and erase that single copy, or print -1 if there is none. Each customer is then one logarithmic search and one erase.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n)
