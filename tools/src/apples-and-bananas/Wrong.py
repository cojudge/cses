import sys
from collections import Counter

# Naive attempt: every banana is treated as having the most frequent
# banana weight.
data = list(map(int, sys.stdin.buffer.read().split()))
k, n, m = data[0], data[1], data[2]
apples = data[3:3 + n]
bananas = data[3 + n:3 + n + m]
apple_freq = Counter(apples)
mode_weight, mode_count = Counter(bananas).most_common(1)[0]
out = []
for w in range(2, 2 * k + 1):
    out.append(str(apple_freq.get(w - mode_weight, 0) * mode_count))
sys.stdout.write(' '.join(out) + '\n')
