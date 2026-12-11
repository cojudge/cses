A class has `n` pupils and `m` friendships between pairs of them. Split the pupils into two teams so that no two friends end up in the same team. The teams may have any sizes (one of them may even be empty).

**Input**

- The first line contains `n` and `m`. The pupils are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: pupils `a` and `b` are friends.

No pupil is friends with themself, and each friendship is listed at most once.

**Output**

Print `n` numbers: for each pupil `1, 2, ..., n`, print `1` or `2`, the team they join. If there are several answers, print any of them.

If no valid split exists, print `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
