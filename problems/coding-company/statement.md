A company has `n` coders with skill levels `t[1], ..., t[n]`. Partition the coders into teams (every coder in exactly one team). The penalty of a team is the difference between the highest and lowest skill in it. Count the partitions whose total penalty is at most `x`, modulo `1,000,000,007`.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `t[1], ..., t[n]`.

**Output**

- Print the number of valid partitions modulo `1,000,000,007`.

**Constraints:**

- 1 ≤ n ≤ 100
- 0 ≤ x ≤ 5000
- 0 ≤ t[i] ≤ 100
