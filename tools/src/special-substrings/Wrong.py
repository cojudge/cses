import sys

# Plausible wrong solution: it counts substrings whose characters are
# all different, instead of substrings where every character of the
# whole string occurs equally often.
data = sys.stdin.buffer.read().split()
if data:
    s = data[0]
    last_seen = {}
    left = 0
    answer = 0
    for right, byte in enumerate(s):
        if byte in last_seen and last_seen[byte] >= left:
            left = last_seen[byte] + 1
        last_seen[byte] = right
        answer += right - left + 1
    sys.stdout.write(str(answer) + "\n")
