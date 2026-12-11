import sys

# Plausible wrong solution: only pairs of even numbers can fail to be
# coprime, forgetting every odd prime that two values might share.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    evens = sum(1 for tok in data[1:1 + n] if int(tok) % 2 == 0)
    total = n * (n - 1) // 2 - evens * (evens - 1) // 2
    sys.stdout.write(str(total) + "\n")
