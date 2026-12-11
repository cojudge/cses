import sys


def z_function(s):
    n = len(s)
    z = [0] * n
    left = right = 0  # s[left:right] matches the prefix s[0:right-left]
    for i in range(1, n):
        if i < right:
            z[i] = min(right - i, z[i - left])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > right:
            left, right = i, i + z[i]
    return z


def prefix_function(s):
    n = len(s)
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]  # fall back to the next shorter border
        if s[i] == s[j]:
            j += 1
        pi[i] = j
    return pi


def main():
    s = sys.stdin.buffer.readline().strip()
    sys.stdout.write(' '.join(map(str, z_function(s))) + '\n' + ' '.join(map(str, prefix_function(s))) + '\n')


main()
