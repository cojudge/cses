A hotel has `n` customers. Customer `i` arrives on day `a[i]` and leaves on day `b[i]`, and needs a room for all days from `a[i]` to `b[i]` inclusive. Two customers can share a room only if their stays do not overlap at all: the second one must arrive strictly after the first one has left.

Find the minimum number of rooms needed and an assignment of a room to every customer.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `a[i]` and `b[i]`.

**Output**

- The first line contains `k`, the minimum number of rooms.
- The second line contains `n` integers: the room number (from `1` to `k`) of each customer, in input order.

If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i] ≤ b[i] ≤ 10^9
