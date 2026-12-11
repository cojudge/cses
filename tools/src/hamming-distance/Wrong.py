import sys

# Naive attempt: only consecutive strings in the input are compared.
data = sys.stdin.buffer.read().split()
strings = [row.decode() for row in data[2:]]
best = min(
    sum(a != b for a, b in zip(strings[i], strings[i + 1]))
    for i in range(len(strings) - 1)
)
sys.stdout.write(str(best) + '\n')
