import sys
# counts substrings WITH repetitions: n - L + 1 of each length
n = len(sys.stdin.readline().strip())
print(*[n - L + 1 for L in range(1, n + 1)])
