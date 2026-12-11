import sys
from bisect import bisect_left

# Plausible wrong solution: it computes the longest strictly decreasing
# subsequence, ignoring the requirement that every mountain between the
# two endpoints of a glide be shorter than the destination.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    h = [int(x) for x in data[1:1 + n]]
    tails = []  # tails[k] = smallest possible last height of a decreasing subsequence of length k+1 (stored negated)
    for x in h:
        v = -x
        i = bisect_left(tails, v)
        if i == len(tails):
            tails.append(v)
        else:
            tails[i] = v
    sys.stdout.write(str(len(tails)) + "\n")
