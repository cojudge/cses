import sys

# Plausible wrong solution: it simulates the greedy process one step
# at a time subtracting the smallest positive digit present, which
# maximises rather than minimises the number of steps.
data = sys.stdin.buffer.read().split()
if data:
    x = int(data[0])
    steps = 0
    while x > 0:
        d = min(int(c) for c in str(x) if c != '0')
        x -= d
        steps += 1
    sys.stdout.write(str(steps) + "\n")
