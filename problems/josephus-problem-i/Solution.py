import sys
from collections import deque


def main():
    n = int(sys.stdin.buffer.read())
    circle = deque(range(1, n + 1))
    order = []
    while circle:
        circle.rotate(-1)             # the first child is skipped and moves to the back
        order.append(circle.popleft())  # the next child leaves (a lone child leaves right away)
    print(' '.join(map(str, order)))


main()
