import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    heights = [int(x) for x in data[1:1 + n]]

    # Largest rectangle in a histogram with a monotone increasing
    # stack (plus a zero-height sentinel board at the end). When a
    # board is popped by a shorter board, its height times the width
    # between the new stack top and the current board is the widest
    # rectangle having that board's height.
    best = 0
    stack = []
    for i in range(n + 1):
        cur = heights[i] if i < n else 0
        while stack and heights[stack[-1]] > cur:
            height = heights[stack.pop()]
            left = stack[-1] if stack else -1
            area = height * (i - left - 1)
            if area > best:
                best = area
        stack.append(i)

    sys.stdout.write(str(best) + "\n")


main()
