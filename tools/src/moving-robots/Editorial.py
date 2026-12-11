import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    k = int(data[0])

    def neighbours(cell):
        x, y = divmod(cell, 8)
        result = []
        if x > 0:
            result.append(cell - 8)
        if x < 7:
            result.append(cell + 8)
        if y > 0:
            result.append(cell - 1)
        if y < 7:
            result.append(cell + 1)
        return result

    neighbour_lists = [neighbours(cell) for cell in range(64)]

    # dist[start][cell] = probability that the robot starting at `start`
    # is on `cell` after the steps done so far. All 64 robots are
    # advanced together, one step at a time.
    dist = [[0.0] * 64 for _ in range(64)]
    for start in range(64):
        dist[start][start] = 1.0
    for _ in range(k):
        nxt = [[0.0] * 64 for _ in range(64)]
        for start in range(64):
            row = dist[start]
            next_row = nxt[start]
            for cell, p in enumerate(row):
                if p:
                    share = p / len(neighbour_lists[cell])
                    for nb in neighbour_lists[cell]:
                        next_row[nb] += share
        dist = nxt

    # Linearity of expectation: sum over squares of P(square is empty).
    # Robots move independently, so for a target square the empty
    # probability is the product over all starting squares of
    # (1 - probability that robot ends on the target).
    expected = 0.0
    for target in range(64):
        empty_prob = 1.0
        for start in range(64):
            empty_prob *= 1.0 - dist[start][target]
        expected += empty_prob

    sys.stdout.write(f"{expected:.6f}\n")


main()
