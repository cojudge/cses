## Approach

Sort the applicants by decreasing `x − y`. In an optimal selection the chosen programmers can be assumed to come from a prefix of this order and the chosen artists from the remaining suffix: if a programmer sat to the right of an artist, swapping their roles never decreases the total. So it suffices to evaluate every split point: the best `a` programming skills in the prefix and the best `b` artistic skills in the suffix, each maintained incrementally with a min-heap holding the currently kept top skills and their sum.

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting and the heap sweeps
- **Space Complexity:** O(n)
