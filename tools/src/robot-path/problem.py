DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A robot starts at the point `(0, 0)` and receives `n` commands. Each command moves it a given distance up, down, left or right.

The robot stops after the last command, or immediately when it reaches a point it has visited before (the starting point counts as visited). Compute the total distance the robot travels.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains a character `d` and an integer `x`: move distance `x` in direction `d`, where `d` is `U` (up), `D` (down), `L` (left) or `R` (right).

**Output**

The total distance travelled.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ x ≤ 10^6
'''

HINTS = [
    'Whether the robot has revisited a point within the first k commands is monotone in k, so binary search for the first command during which it happens.',
    'Checking a prefix means detecting whether a set of axis-parallel segments has an intersection (sweep line with a Fenwick tree). Shorten each segment by half a unit at its end so that consecutive segments do not touch. Then find the first hit along the bad segment directly.',
]

SAMPLES = [('5\nU 2\nR 3\nD 1\nL 5\nU 2\n', '9\n')]


def cmds(lst):
    return f'{len(lst)}\n' + ''.join(f'{d} {x}\n' for d, x in lst)


def spiral(k, scale=1, start=1):
    dirs = 'URDL'
    return [(dirs[i % 4], (start + i // 2) * scale) for i in range(k)]


def gen(rng):
    tests = [
        cmds([('U', 1)]), cmds([('U', 5), ('D', 3)]), cmds([('R', 2), ('U', 1), ('L', 1), ('D', 1)]),
        cmds([('R', 1000000)] * 3 + [('L', 1)]),
        cmds([(rng.choice('UDLR'), rng.randint(1, 3)) for _ in range(30)]),
        cmds([(rng.choice('UDLR'), rng.randint(1, 1000)) for _ in range(2000)]),
    ]
    s = spiral(60000, 10)                     # outward spiral, never revisits
    tests.append(cmds(s + [('R', 1)]))
    s = spiral(60000, 10)
    # last move goes back into the interior and crosses earlier turns
    tests.append(cmds(s + [({'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}[s[-1][0]], 10**6)]))
    stairs = []
    for i in range(8000):
        stairs += [('U', rng.randint(1, 10**6)), ('R', rng.randint(1, 10**6))]
    stairs += [('D', 10**6), ('L', 10**6)]
    tests.append(cmds(stairs))
    # inward-looking long zigzag that eventually hits itself
    zig = []
    for i in range(10000):
        zig += [('R', 1000), ('U', 1), ('L', 1000), ('U', 1)]
    zig = zig[:39999] + [('D', 10**6)]
    tests.append(cmds(zig))
    return tests
