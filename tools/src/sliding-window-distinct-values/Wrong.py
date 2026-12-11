import sys
# recomputes a set for every window: O(n*k)
d = sys.stdin.buffer.read().split()
n, k = int(d[0]), int(d[1]); x = d[2:2 + n]
print(' '.join(str(len(set(x[s:s + k]))) for s in range(n - k + 1)))
