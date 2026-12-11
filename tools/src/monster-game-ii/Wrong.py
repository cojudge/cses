import sys

# Naive attempt: kill every monster, never escaping.
data = list(map(int, sys.stdin.buffer.read().split()))
n, skill = data[0], data[1]
strengths = data[2:2 + n]
factors = data[2 + n:2 + 2 * n]
total = 0
for s, f in zip(strengths, factors):
    total += s * skill
    skill = f
sys.stdout.write(str(total) + '\n')
