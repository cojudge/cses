There are `n` cities and no roads at first. Each day one new two-way road is built, `m` roads in total. A component is a maximal group of cities that can all reach each other.

After each day, report the number of components and the size of the largest component.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: the road built that day joins `a` and `b`.

Every road joins two different cities.

**Output**

Print `m` lines, each with two integers: the number of components and the size of the largest component after that day.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
