Every nonnegative integer can be written as a sum of four squares of nonnegative integers (an application of Lagrange's four-square theorem). Given `n`, print four nonnegative integers `a, b, c, d` with `n = a^2 + b^2 + c^2 + d^2`. If there are several answers, print any of them.

**Input**

- The first line contains `t`, the number of test cases.
- Each of the next `t` lines contains one integer `n`.

**Output**

For each test case print four nonnegative integers `a b c d` whose squares sum to `n`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 0 ≤ n ≤ 10^7
- the sum of all `n` over the test cases is at most 10^7
