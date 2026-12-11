You are given an acyclic directed graph (DAG) with `n` nodes and `m` edges. Determine whether the vertex set can be partitioned into two directed paths (each node appears in exactly one path, consecutive nodes in a path are joined by a directed edge; not all graph edges need to be used). One of the two paths may be empty.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: a directed edge from `a` to `b`.

**Output**

First print `YES` if the two paths can be formed, or `NO` otherwise. If the answer is `YES`, print the two paths on the following two lines. Each line starts with the number of nodes in the path, followed by the nodes of the path in order. If there are several solutions, print any of them.

**Constraints:**

- 2 ≤ n ≤ 2·10^5
- 0 ≤ m ≤ 5·10^5
