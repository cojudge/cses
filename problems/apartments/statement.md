There are `n` applicants and `m` free apartments. Applicant `i` wants an apartment of size about `a[i]` and will accept any apartment whose size `s` satisfies `|a[i] - s| ≤ k`. Each apartment can be given to at most one applicant, and each applicant gets at most one apartment.

Find the largest number of applicants that can be housed.

**Input**

- The first line contains `n`, `m` and `k`.
- The second line contains `n` integers `a[1], ..., a[n]`: the desired sizes.
- The third line contains `m` integers `b[1], ..., b[m]`: the sizes of the apartments.

**Output**

One integer: the maximum number of applicants that get an apartment.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 0 ≤ k ≤ 10^9
- 1 ≤ a[i], b[j] ≤ 10^9
