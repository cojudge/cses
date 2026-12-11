import sys

# Naive attempt: always print an all-zero array when the first
# constraint happens to be satisfiable by it, else NO.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
cons = []
pos = 2
for _ in range(m):
    cons.append((data[pos], data[pos + 1], data[pos + 2]))
    pos += 3
if all(s == 0 for _, _, s in cons):
    sys.stdout.write('YES\n' + ' '.join(['0'] * n) + '\n')
else:
    sys.stdout.write('NO\n')
