List `A` consists of `n` positive integers, and list `B` contains the sums of all pairs of elements of `A` (there are `n(n-1)/2` such sums). Given `B`, reconstruct any list `A` producing it. If several answers exist, print any of them.

**Input**

- The first line contains `n`.
- The second line contains the `n(n-1)/2` integers of `B` (in any order).

**Output**

Print `n` positive integers forming a list `A` whose pairwise sums are exactly the given multiset `B`, in any order.

**Constraints:**

- 3 ≤ n ≤ 100
- a valid `A` with values between `1` and `10^9` exists
