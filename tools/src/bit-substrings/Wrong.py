import sys

# Plausible wrong solution: it counts only substrings that start and
# end exactly on ones, ignoring the possible zero extensions on
# either side (and all-zero substrings).
data = sys.stdin.buffer.read().split()
if data:
    s = data[0].decode()
    m = s.count('1')
    answer = [0] * (len(s) + 1)
    for k in range(1, m + 1):
        answer[k] = m - k + 1
    sys.stdout.write(' '.join(map(str, answer)) + "\n")
