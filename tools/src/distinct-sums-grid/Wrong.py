import sys
n = int(sys.stdin.read())
if n <= 2: print('IMPOSSIBLE'); sys.exit()
# row i is constant i: row sums distinct, but all column sums equal
print('\n'.join(' '.join([str(i)] * n) for i in range(1, n + 1)))
