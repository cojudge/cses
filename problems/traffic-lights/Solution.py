import sys


def main():
    data = sys.stdin.buffer.read().split()
    street, n = int(data[0]), int(data[1])
    lights = [int(v) for v in data[2:2 + n]]

    # Offline trick: build the street with all lights, then remove them in reverse order.
    # Removal merges two neighbouring gaps, so the longest gap can only grow.
    order = sorted(set(lights) | {0, street})
    index_of = {p: i for i, p in enumerate(order)}
    prev = list(range(-1, len(order) - 1))
    nxt = list(range(1, len(order) + 1))
    longest = max(order[i + 1] - order[i] for i in range(len(order) - 1))

    answers = [0] * n
    for step in range(n - 1, -1, -1):
        answers[step] = longest
        i = index_of[lights[step]]
        left, right = prev[i], nxt[i]
        nxt[left] = right
        prev[right] = left
        longest = max(longest, order[right] - order[left])
    sys.stdout.write(' '.join(map(str, answers)) + '\n')


main()
