import sys

# Naive attempt: only odd-length palindromes are considered (Manacher d1),
# so a longer even palindrome is missed.
s = sys.stdin.buffer.read().split()[0].decode()
n = len(s)
d1 = [0] * n
best_start, best_len = 0, 1
l, r = 0, -1
for i in range(n):
    k = 1 if i > r else min(d1[l + r - i], r - i + 1)
    while i - k >= 0 and i + k < n and s[i - k] == s[i + k]:
        k += 1
    d1[i] = k
    k -= 1
    if i + k > r:
        l, r = i - k, i + k
    length = 2 * d1[i] - 1
    if length > best_len:
        best_len = length
        best_start = i - d1[i] + 1
sys.stdout.write(s[best_start:best_start + best_len] + '\n')
