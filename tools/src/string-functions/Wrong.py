import sys
# sets z(1) = n (the whole string matches itself) instead of 0
s = sys.stdin.buffer.readline().strip(); n = len(s); z = [0] * n; l = r = 0
for i in range(1, n):
    if i < r: z[i] = min(r - i, z[i - l])
    while i + z[i] < n and s[z[i]] == s[i + z[i]]: z[i] += 1
    if i + z[i] > r: l, r = i, i + z[i]
z[0] = n; pi = [0] * n
for i in range(1, n):
    j = pi[i - 1]
    while j and s[i] != s[j]: j = pi[j - 1]
    pi[i] = j + (s[i] == s[j])
print(*z); print(*pi)
