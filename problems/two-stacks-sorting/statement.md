Given a permutation of `1, ..., n`, sort it using two stacks. You repeatedly either move the next input element onto stack 1 or stack 2, or move the top element of either stack to the output. The output must be `1, 2, ..., n`. For each input element print the stack it should go to, or print `IMPOSSIBLE` if no assignment works. If there are several answers, print any of them.

**Input**

- The first line contains `n`.
- The second line contains the permutation.

**Output**

- Print `n` integers (`1` or `2`): for each input element, the stack it goes to. Or print the single word `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- the input is a permutation of `1, ..., n`
