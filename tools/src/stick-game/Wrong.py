import sys

# Plausible wrong solution: since a removal of 1 is always available,
# every heap can be emptied by the player to move, so it calls every
# position winning and never looks for a move to a losing heap.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    sys.stdout.write("W" * n + "\n")
