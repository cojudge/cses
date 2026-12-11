import sys

# Plausible wrong solution: it pretends the robots end up uniformly
# spread over the board, ignoring that each robot only walks k steps.
data = sys.stdin.buffer.read().split()
if data:
    expected = 64 * (63 / 64) ** 64
    sys.stdout.write(f"{expected:.6f}\n")
