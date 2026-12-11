import sys

# Naive attempt: only report the longest border, missing the shorter ones.
s = sys.stdin.buffer.read().split()[0]
n = len(s)
pi = [0] * n
for i in range(1, n):
    j = pi[i - 1]
    while j > 0 and s[i] != s[j]:
        j = pi[j - 1]
    if s[i] == s[j]:
        j += 1
    pi[i] = j
sys.stdout.write((str(pi[-1]) if n and pi[-1] else '') + '\n')
