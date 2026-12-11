There are two containers with volumes `a` and `b`. Operations fill a container, empty a container, or pour water from one container into the other until the source is empty or the destination is full. Starting from two empty containers, the goal is to have exactly `x` units of water in container A. Determine, for each test case, whether this is possible.

**Input**

- The first line contains `n`, the number of test cases.
- Each of the following `n` lines contains `a`, `b`, and `x`.

**Output**

- For each test case print `YES` if the goal is reachable and `NO` otherwise.

**Constraints:**

- 1 ≤ n ≤ 1000
- 1 ≤ a, b, x ≤ 10^9
