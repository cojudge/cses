import sys
# greedy: always cut a piece where its two halves are as balanced as possible
d = sys.stdin.buffer.read().split(); n = int(d[0]); x = [int(v) for v in d[1:1 + n]]
pre = [0]
for v in x: pre.append(pre[-1] + v)
cost = 0; stack = [(0, n - 1)]
while stack:
    i, j = stack.pop()
    if i == j: continue
    total = pre[j + 1] - pre[i]; cost += total
    lo, hi = i, j - 1
    while lo < hi:  # first k with left part >= half
        mid = (lo + hi) // 2
        if 2 * (pre[mid + 1] - pre[i]) >= total: hi = mid
        else: lo = mid + 1
    k = lo
    if k > i and abs(2 * (pre[k] - pre[i]) - total) < abs(2 * (pre[k + 1] - pre[i]) - total): k -= 1
    stack += [(i, k), (k + 1, j)]
print(cost)
