import sys
# builds a set for every query: O(n·q)
d = sys.stdin.buffer.read().split()
n, q = int(d[0]), int(d[1]); x = d[2:2 + n]
print('\n'.join(str(len(set(x[int(d[2 + n + 2 * t]) - 1:int(d[3 + n + 2 * t])]))) for t in range(q)))
