`n` family members order one pizza, and there are `m` possible toppings; the pizza may contain any subset of them. Every family member states two wishes, each of the form "topping `x` is good" (`+ x`) or "topping `x` is bad" (`- x`). A wish is fulfilled if a good topping is on the pizza or a bad topping is not.

Choose the toppings so that every family member has at least one of their two wishes fulfilled.

**Input**

- The first line contains `n` and `m`. The toppings are numbered `1, 2, ..., m`.
- Each of the next `n` lines contains two wishes, each written as `+ x` or `- x`.

**Output**

Print `m` symbols separated by spaces: for topping `i`, `+` if it is on the pizza and `-` otherwise. If there are several answers, print any of them.

If no choice satisfies everybody, print `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n, m ≤ 10^5
- 1 ≤ x ≤ m
