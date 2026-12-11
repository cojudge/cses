import sys

# Plausible wrong solution: it always cuts the next required piece off
# the current stick, paying the whole remaining length at every cut.
data = sys.stdin.buffer.read().split()
if data:
    x = int(data[0])
    n = int(data[1])
    pieces = [int(v) for v in data[2:2 + n]]
    cost = 0
    remaining = x
    for piece in pieces[:-1]:
        cost += remaining
        remaining -= piece
    sys.stdout.write(str(cost) + "\n")
