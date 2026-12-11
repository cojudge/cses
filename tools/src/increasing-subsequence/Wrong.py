import sys
from bisect import bisect_right

# Plausible wrong solution: bisect_right computes the longest
# non-decreasing subsequence, so equal values may be taken repeatedly.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    tails = []
    for token in data[1:1 + n]:
        x = int(token)
        pos = bisect_right(tails, x)
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x
    sys.stdout.write(str(len(tails)) + "\n")
