There are `n` concert tickets, each with a price. `m` customers arrive one after another. Each customer names the maximum price they are willing to pay and then buys the most expensive remaining ticket whose price does not exceed that maximum. A sold ticket is gone.

For every customer, print the price they pay.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `h[1], ..., h[n]`: the ticket prices.
- The third line contains `m` integers `t[1], ..., t[m]`: the maximum prices, in the order the customers arrive.

**Output**

`m` lines: the price each customer pays, or `-1` if they cannot buy any ticket.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ h[i], t[i] ≤ 10^9
