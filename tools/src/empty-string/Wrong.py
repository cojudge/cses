import sys

# Plausible wrong solution: it always deletes the leftmost adjacent
# equal pair, so it counts at most one deletion sequence.
data = sys.stdin.buffer.read().split()
if data:
    s = data[0].decode()
    while True:
        found = -1
        for i in range(len(s) - 1):
            if s[i] == s[i + 1]:
                found = i
                break
        if found < 0:
            break
        s = s[:found] + s[found + 2:]
    sys.stdout.write(("1" if s == "" else "0") + "\n")
