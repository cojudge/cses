You have `n` tasks; task `i` takes `a[i]` time units and has deadline `d[i]`. You do all tasks one after another without breaks, in an order you choose, starting at time `0`. For each task you receive a reward of `d[i] - f[i]`, where `f[i]` is the time at which you finish it. The reward may be negative.

Find the maximum possible total reward.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `a[i]` and `d[i]`.

**Output**

One integer: the maximum total reward.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i], d[i] ≤ 10^6
