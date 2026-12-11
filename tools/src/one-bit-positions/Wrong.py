import sys

# Naive attempt: only consecutive ones in the string are paired up, so
# pairs skipping over an intermediate one are missed.
s = sys.stdin.buffer.read().split()[0].decode()
n = len(s)
positions = [i for i, ch in enumerate(s) if ch == '1']
answer = [0] * n
for prev, cur in zip(positions, positions[1:]):
    answer[cur - prev] += 1
sys.stdout.write(' '.join(str(answer[k]) for k in range(1, n)) + '\n')
