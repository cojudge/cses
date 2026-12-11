import sys

# Plausible wrong solution: it prints only the smallest period
# n - pi[n-1], forgetting the longer periods from shorter borders.
data = sys.stdin.buffer.read().split()
if data:
    s = data[0]
    n = len(s)
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j
    smallest = n - (pi[-1] if n else 0)
    sys.stdout.write(str(smallest) + "\n")
