import sys
n, k = map(int, sys.stdin.read().split())
low, high, res = 1, n, []
for _ in range(n):
    r = high - low + 1
    if k > r - 1:      # off by one: should be >=
        res.append(high); high -= 1; k -= r - 1
    else:
        res.append(low); low += 1
print(' '.join(map(str, res)))
