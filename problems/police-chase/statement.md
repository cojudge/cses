A robber is escaping from the bank at crossing `1` to the harbour at crossing `n`. The city has `m` two-way streets. The police want to close as few streets as possible so that no route from the bank to the harbour remains.

Find the minimum number of streets to close and list them.

**Input**

- The first line contains `n` and `m`. The crossings are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a street between crossings `a` and `b`.

There is at most one street between any two crossings.

**Output**

First print `k`, the minimum number of streets to close. Then print `k` lines, each with the two crossings of a closed street. If there are several answers, print any of them.

**Constraints:**

- 2 ≤ n ≤ 500
- 1 ≤ m ≤ 1000
- 1 ≤ a, b ≤ n
