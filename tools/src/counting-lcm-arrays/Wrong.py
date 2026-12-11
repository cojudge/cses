import sys

# Plausible wrong solution: it lets every a[i] be any divisor of k
# independently (d(k)^n arrays in total), ignoring that each adjacent
# pair must actually have lcm exactly k.
MOD = 1_000_000_007
data = sys.stdin.buffer.read().split()
if data:
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        n, k = int(data[idx]), int(data[idx + 1])
        idx += 2
        divisors = sum(1 for d in range(1, int(k ** 0.5) + 1) if k % d == 0) * 2
        if int(k ** 0.5) ** 2 == k:
            divisors -= 1
        out.append(str(pow(divisors, n, MOD)))
    sys.stdout.write("\n".join(out) + "\n")
