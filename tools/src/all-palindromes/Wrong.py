import sys

# Plausible wrong solution: it only considers odd palindromes, so every
# even-length longest palindrome is reported too short.
data = sys.stdin.buffer.read().split()
if data:
    s = data[0].decode()
    n = len(s)
    d1 = [0] * n
    left, right = 0, -1
    for c in range(n):
        k = 1 if c > right else min(d1[left + right - c], right - c + 1)
        while c - k >= 0 and c + k < n and s[c - k] == s[c + k]:
            k += 1
        d1[c] = k
        k -= 1
        if c + k > right:
            left, right = c - k, c + k

    answers = []
    odd_lo = 0
    for r in range(n):
        while odd_lo <= r and odd_lo + d1[odd_lo] - 1 < r:
            odd_lo += 1
        answers.append(str(2 * (r - odd_lo) + 1))
    sys.stdout.write(' '.join(answers) + '\n')
