import sys

# Naive attempt: report the area plus one as the interior count and
# forget the boundary correction of Pick's theorem.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
xs = data[1::2][:n]
ys = data[2::2][:n]
doubled = 0
for i in range(n):
    j = (i + 1) % n
    doubled += xs[i] * ys[j] - xs[j] * ys[i]
sys.stdout.write(f'{abs(doubled) // 2 + 1} 0\n')
