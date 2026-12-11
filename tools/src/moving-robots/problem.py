DIFFICULTY = 'Medium'
COMPARE = 'float:1e-6'
TIME_LIMIT_MS = 2000

STATEMENT = '''
An 8×8 chessboard has one robot on every square. Each robot independently makes `k` moves; on each move it steps one square left, right, up or down, never leaving the board, choosing uniformly at random among the directions that stay on the board (so a corner robot has 2 choices, an edge robot 3, and an interior robot 4). Several robots may end on the same square. Calculate the expected number of squares that are empty after the `k` moves.

**Input**

- The only input line contains `k`.

**Output**

Print the expected number of empty squares rounded to six decimal places.

**Constraints:**

- 1 ≤ k ≤ 100
'''

HINTS = ['By linearity of expectation the answer is the sum over squares of the probability that the square is empty. For a fixed target square that probability is a product over all starting squares.']

SAMPLES = [('10\n', '23.120740\n')]


def gen(rng):
    tests = ['1\n', '2\n', '3\n', '10\n', '50\n']
    for _ in range(4):
        tests.append(f'{rng.randint(1, 100)}\n')
    # One maximum-size test.
    tests.append('100\n')
    return tests


def solve(inp):
    k = int(inp.split()[0])
    cells = [(x, y) for x in range(8) for y in range(8)]
    index = {c: i for i, c in enumerate(cells)}
    neighbours = []
    for x, y in cells:
        nb = []
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < 8 and 0 <= ny < 8:
                nb.append(index[(nx, ny)])
        neighbours.append(nb)

    # final_probs[start][target] = probability a robot starting at
    # `start` sits on `target` after k steps.
    final_probs = []
    for start in range(64):
        cur = [0.0] * 64
        cur[start] = 1.0
        for _ in range(k):
            nxt = [0.0] * 64
            for cell, p in enumerate(cur):
                if p:
                    share = p / len(neighbours[cell])
                    for nb in neighbours[cell]:
                        nxt[nb] += share
            cur = nxt
        final_probs.append(cur)

    expected = 0.0
    for target in range(64):
        empty_prob = 1.0
        for start in range(64):
            empty_prob *= 1.0 - final_probs[start][target]
        expected += empty_prob
    return f'{expected:.6f}\n'
