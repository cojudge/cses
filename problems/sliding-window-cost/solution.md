## Approach

For a fixed window, the total cost `Σ|x − t|` is minimised by choosing `t` as a median of the window. With the median `med`, the cost splits into `med·c − s` for the `c` elements of sum `s` that are at most `med`, plus `(windowSum − s) − med·(k − c)` for the rest. Keep the window in two Fenwick trees over compressed values, one for counts and one for sums. Find the `⌈k/2⌉`-th smallest by binary lifting, then read `c` and `s` with a prefix query. Two balanced multisets with running sums work too. Costs reach about `10^5 · 10^9`, so 32-bit integers overflow.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    x = [int(v) for v in data[2:2 + n]]
    values = sorted(set(x))
    rank = {v: i + 1 for i, v in enumerate(values)}
    m = len(values)
    r = [rank[v] for v in x]
    count = [0] * (m + 1)   # Fenwick tree of counts per rank
    total = [0] * (m + 1)   # Fenwick tree of value sums per rank
    top = 1 << m.bit_length()

    def update(i, c, s):
        while i <= m:
            count[i] += c
            total[i] += s
            i += i & -i

    def lowest(target):
        """Rank of the target-th smallest element, and the count and sum of all elements up to that rank."""
        pos, cnt = 0, 0
        step = top
        while step:
            nxt = pos + step
            if nxt <= m and cnt + count[nxt] < target:
                pos = nxt
                cnt += count[nxt]
            step >>= 1
        rank_found = pos + 1
        # count and sum of all elements with rank <= rank_found (includes every copy of the median)
        c_at, s_at = 0, 0
        j = rank_found
        while j > 0:
            c_at += count[j]
            s_at += total[j]
            j -= j & -j
        return rank_found, c_at, s_at

    middle = (k + 1) // 2
    window_sum = 0
    out = []
    for i in range(n):
        update(r[i], 1, x[i])
        window_sum += x[i]
        if i >= k:
            update(r[i - k], -1, -x[i - k])
            window_sum -= x[i - k]
        if i >= k - 1:
            med_rank, below_cnt, below_sum = lowest(middle)
            med = values[med_rank - 1]
            # elements <= median are raised to it, elements above are lowered to it
            cost = med * below_cnt - below_sum + (window_sum - below_sum) - med * (k - below_cnt)
            out.append(cost)
    sys.stdout.write(' '.join(map(str, out)) + '\n')


main()
```
