import sys

# Plausible wrong solution: sum floor(n / a[i]) over the primes,
# forgetting that integers divisible by two listed primes are
# counted twice (no inclusion-exclusion).
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    k = int(data[1])
    total = sum(n // int(data[2 + i]) for i in range(k))
    sys.stdout.write(str(total) + "\n")
