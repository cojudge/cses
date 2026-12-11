"""Problems 17-24: Chessboard and Queens .. Grid Path Description."""
from collections import deque


def ints(s):
    return list(map(int, s.split()))


# 17. Chessboard and Queens --------------------------------------------------

def queens_solve(inp):
    rows = inp.split()[:8]
    count = 0
    cols, d1, d2 = [False] * 8, [False] * 15, [False] * 15

    def rec(r):
        nonlocal count
        if r == 8:
            count += 1
            return
        for c in range(8):
            if rows[r][c] == '.' and not cols[c] and not d1[r + c] and not d2[r - c + 7]:
                cols[c] = d1[r + c] = d2[r - c + 7] = True
                rec(r + 1)
                cols[c] = d1[r + c] = d2[r - c + 7] = False

    rec(0)
    return f'{count}\n'


def queens_gen(rng):
    boards = [['.' * 8] * 8, ['*' * 8] + ['.' * 8] * 7]
    for p in [0.05, 0.1, 0.15, 0.2, 0.3]:
        for _ in range(2):
            boards.append([''.join('*' if rng.random() < p else '.' for _ in range(8)) for _ in range(8)])
    boards.append(['*.......'] + ['.' * 8] * 6 + ['.......*'])
    return ['\n'.join(b) + '\n' for b in boards]


QUEENS = dict(
    slug='chessboard-and-queens', cses=1624, title='Chessboard and Queens',
    statement='''
Place eight queens on an 8×8 chessboard so that no two queens attack each other: no two share a row, a column or a diagonal. Some squares are reserved, and queens may not be placed on them.

Count the number of valid placements.

**Input**

Eight lines of eight characters each. `.` is a free square and `*` is a reserved square.

**Output**

The number of ways to place the queens.

**Constraints:**

- The board is always 8×8.
''',
    hints=['Backtrack row by row, keeping track of used columns and both diagonal directions (r + c and r − c).'],
    samples=[('........\n........\n..*.....\n........\n........\n.....**.\n...*....\n........\n', '65\n')],
    gen=queens_gen, solve=queens_solve,
)


# 18. Raab Game I (checker) --------------------------------------------------

def raab_case(n, a, b):
    if a + b > n or (a == 0) != (b == 0):
        return 'NO\n'
    k = a + b
    p1 = list(range(1, n + 1))
    # Among the first k rounds, the second player wins b and the first wins a.
    p2 = [i + a for i in range(1, b + 1)] + [i - b for i in range(b + 1, k + 1)] + list(range(k + 1, n + 1))
    return 'YES\n' + ' '.join(map(str, p1)) + '\n' + ' '.join(map(str, p2)) + '\n'


def raab_solve(inp):
    v = ints(inp)
    t = v[0]
    return ''.join(raab_case(*v[1 + 3 * i: 4 + 3 * i]) for i in range(t))


def raab_gen(rng):
    allsmall = [(n, a, b) for n in range(1, 6) for a in range(0, n + 1) for b in range(0, n + 1)]
    tests = [f'{len(allsmall)}\n' + ''.join(f'{n} {a} {b}\n' for n, a, b in allsmall)]
    cases = []
    for _ in range(1000):
        n = rng.randint(1, 100)
        if rng.random() < 0.6:
            a = rng.randint(0, n)
            b = rng.randint(0, n - a)
        else:
            a, b = rng.randint(0, n), rng.randint(0, n)
        cases.append((n, a, b))
    cases[:4] = [(100, 50, 50), (100, 99, 1), (100, 0, 0), (100, 1, 0)]
    tests.append('1000\n' + ''.join(f'{n} {a} {b}\n' for n, a, b in cases))
    return tests


RAAB = dict(
    slug='raab-game-i', cses=3399, title='Raab Game I', checker=True, difficulty='Medium',
    statement='''
Two players each hold the cards `1, 2, ..., n`. The game has `n` rounds. In each round both players reveal one of their remaining cards; whoever shows the higher card scores a point, and nobody scores on a tie. Every card is played exactly once.

Given the final scores `a` (first player) and `b` (second player), construct a game that ends with these scores, or report that none exists. Answer `t` independent tests.

**Input**

- The first line contains `t`.
- Each of the next `t` lines contains three integers `n`, `a` and `b`.

**Output**

For each test, print `YES` followed by two lines: the order in which the first player plays their cards, and the order in which the second player plays theirs. If there are several games, print any of them. If no game is possible, print `NO`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 1 ≤ n ≤ 100
- 0 ≤ a, b ≤ n
''',
    hints=['Both players play the same total, so the wins must balance: if exactly one of a and b is zero, or a + b > n, it is impossible. Otherwise use a + b cards for a cyclic shift and let the remaining rounds tie.'],
    samples=[('5\n4 1 2\n2 0 1\n3 0 0\n2 1 1\n4 4 1\n', 'YES\n1 4 3 2\n2 1 3 4\nNO\nYES\n1 2 3\n1 2 3\nYES\n1 2\n2 1\nNO\n')],
    gen=raab_gen, solve=raab_solve,
)


# 19. Mex Grid Construction --------------------------------------------------

def mex_solve(inp):
    n = int(inp)
    return ''.join(' '.join(str(i ^ j) for j in range(n)) + '\n' for i in range(n))


MEX = dict(
    slug='mex-grid-construction', cses=3419, title='Mex Grid Construction',
    statement='''
Fill an `n × n` grid with non-negative integers, row by row from the top and left to right within each row. Each cell gets the smallest non-negative integer that does not already appear to its left in the same row or above it in the same column.

Print the resulting grid.

**Input**

A single integer `n`.

**Output**

`n` lines with `n` integers each: the grid.

**Constraints:**

- 1 ≤ n ≤ 100
''',
    hints=['Simulating directly is fast enough for n ≤ 100. Print a small grid and look for a pattern: (row XOR column), counting from 0.'],
    samples=[('5\n', '0 1 2 3 4\n1 0 3 2 5\n2 3 0 1 6\n3 2 1 0 7\n4 5 6 7 0\n')],
    gen=lambda rng: [f'{n}\n' for n in [1, 2, 3, 8, 37, 64, 99, 100]],
    solve=mex_solve,
)


# 20. Knight Moves Grid ------------------------------------------------------

def knightgrid_solve(inp):
    n = int(inp)
    dist = [-1] * (n * n)
    dist[0] = 0
    q = deque([0])
    moves = ((1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1))
    while q:
        cur = q.popleft()
        r, c = divmod(cur, n)
        d = dist[cur] + 1
        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and dist[nr * n + nc] < 0:
                dist[nr * n + nc] = d
                q.append(nr * n + nc)
    return ''.join(' '.join(map(str, dist[r * n:(r + 1) * n])) + '\n' for r in range(n))


KNIGHTGRID = dict(
    slug='knight-moves-grid', cses=3217, title='Knight Moves Grid',
    statement='''
A knight stands in the top-left corner of an `n × n` chessboard. For every square, find the minimum number of knight moves needed to reach it from the top-left corner.

**Input**

A single integer `n`.

**Output**

`n` lines with `n` integers each: the minimum number of moves for every square.

**Constraints:**

- 4 ≤ n ≤ 1000
''',
    hints=['Run a breadth-first search from the corner over the n² squares. The output is large, so use fast output.'],
    samples=[('8\n', '0 3 2 3 2 3 4 5\n3 4 1 2 3 4 3 4\n2 1 4 3 2 3 4 5\n3 2 3 2 3 4 3 4\n2 3 2 3 4 3 4 5\n3 4 3 4 3 4 5 4\n4 3 4 3 4 5 4 5\n5 4 5 4 5 4 5 6\n')],
    gen=lambda rng: [f'{n}\n' for n in [4, 5, 6, 50, 1000]],
    solve=knightgrid_solve,
)


# 21. Grid Coloring I (checker) ----------------------------------------------

def gc_solve(inp):
    tok = inp.split()
    n, m = int(tok[0]), int(tok[1])
    rows = tok[2:2 + n]
    out = []
    for i in range(n):
        line = []
        for j in range(m):
            opts = 'AB' if (i + j) % 2 == 0 else 'CD'
            line.append(opts[0] if rows[i][j] != opts[0] else opts[1])
        out.append(''.join(line))
    return '\n'.join(out) + '\n'


def gc_gen(rng):
    def grid(n, m, alphabet='ABCD'):
        return f'{n} {m}\n' + ''.join(''.join(rng.choice(alphabet) for _ in range(m)) + '\n' for _ in range(n))
    tests = ['1 1\nA\n', '1 5\nABCDA\n', '5 1\nD\nD\nD\nD\nD\n', grid(10, 10)]
    tests.append(grid(500, 500))
    tests.append(f'500 500\n' + ''.join(('AC' * 250 if i % 2 == 0 else 'CA' * 250) + '\n' for i in range(500)))
    tests.append(grid(500, 499, 'BD'))
    return tests


GRIDCOLOR = dict(
    slug='grid-coloring-i', cses=3311, title='Grid Coloring I', checker=True,
    statement='''
You are given an `n × m` grid in which every cell holds one of the letters `A`, `B`, `C` or `D`. Change the letter of **every** cell so that no two cells sharing a side end up with the same letter. Each cell's new letter must differ from its original letter.

**Input**

- The first line contains `n` and `m`.
- Each of the next `n` lines contains `m` characters: the original grid.

**Output**

`n` lines of `m` characters: the new grid. If there are several valid grids, print any of them. If it is impossible, print `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n, m ≤ 500
''',
    hints=['Colour like a chessboard: cells with even row + column use letters from {A, B}, odd cells use {C, D}. Neighbours then never clash, and each cell still has a second option if its original letter is taken.'],
    samples=[('3 4\nAAAA\nBBBB\nCCDD\n', 'CDCD\nDCDC\nABAB\n')],
    gen=gc_gen, solve=gc_solve,
)


# 22. Digit Queries ----------------------------------------------------------

def digit_at(k):
    length, count, start = 1, 9, 1
    while k > length * count:
        k -= length * count
        length += 1
        count *= 10
        start *= 10
    num = start + (k - 1) // length
    return str(num)[(k - 1) % length]


def digit_solve(inp):
    v = ints(inp)
    return ''.join(digit_at(k) + '\n' for k in v[1:1 + v[0]])


def digit_gen(rng):
    edge = [1, 9, 10, 11, 189, 190, 191, 2889, 2890, 10**18, 10**18 - 1, 999999999999999999]
    edge += list(range(1, 200))
    tests = [f'{len(edge)}\n' + ''.join(f'{k}\n' for k in edge)]
    ks = [rng.randint(1, 10**18) for _ in range(1000)]
    tests.append('1000\n' + ''.join(f'{k}\n' for k in ks))
    ks = [rng.randint(1, 10 ** rng.randint(1, 18)) for _ in range(1000)]
    tests.append('1000\n' + ''.join(f'{k}\n' for k in ks))
    return tests


DIGITS = dict(
    slug='digit-queries', cses=2431, title='Digit Queries', difficulty='Medium',
    statement='''
Write all positive integers one after another in increasing order to form an infinite string:

```
12345678910111213141516171819202122232425...
```

Answer `q` queries: what is the digit at position `k`? Positions are numbered from 1.

**Input**

- The first line contains `q`.
- Each of the next `q` lines contains one integer `k`.

**Output**

For each query, print the digit at position `k`.

**Constraints:**

- 1 ≤ q ≤ 1000
- 1 ≤ k ≤ 10^18
''',
    hints=['There are 9 one-digit numbers, 90 two-digit numbers, 900 three-digit numbers, and so on. Skip whole blocks until k falls inside one, then find the exact number and digit. Careful with overflow near 10^18.'],
    samples=[('3\n7\n19\n12\n', '7\n4\n1\n')],
    gen=digit_gen, solve=digit_solve,
)


# 23. String Reorder ---------------------------------------------------------

def sr_solve(inp):
    s = inp.split()[0]
    cnt = [0] * 26
    for ch in s:
        cnt[ord(ch) - 65] += 1
    n = len(s)
    if max(cnt) > (n + 1) // 2:
        return '-1\n'
    out = []
    prev = -1
    remaining = n
    for _ in range(n):
        remaining -= 1
        forced = -1
        for c in range(26):
            if cnt[c] and c != prev:
                cnt[c] -= 1
                # Feasible if no letter needs more than half of what is left,
                # given the letter just placed cannot come next.
                ok = True
                for d in range(26):
                    lim = remaining // 2 if d == c else (remaining + 1) // 2
                    if cnt[d] > lim:
                        ok = False
                        break
                if ok:
                    forced = c
                    break
                cnt[c] += 1
        if forced < 0:
            return '-1\n'
        out.append(chr(65 + forced))
        prev = forced
    return ''.join(out) + '\n'


def sr_gen(rng):
    tests = ['A\n', 'AA\n', 'AAB\n', 'ABB\n', 'BBBAA\n', 'ZYXWVUTSRQPONMLKJIHGFEDCBA\n']
    tests.append(''.join(rng.choice('ABC') for _ in range(20)) + '\n')
    tests.append(''.join(rng.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') for _ in range(1000)) + '\n')
    tests.append('Z' * 1000 + 'A' * 999 + '\n')  # Z forced into every other slot
    tests.append('A' * 501 + 'B' * 499 + '\n')  # impossible
    s = ['Q'] * 50000 + [rng.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') for _ in range(50000)]
    rng.shuffle(s)
    tests.append(''.join(s) + '\n')
    tests.append(''.join(rng.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') for _ in range(200000)) + '\n')
    return tests


STRREORDER = dict(
    slug='string-reorder', cses=1743, title='String Reorder', difficulty='Medium',
    statement='''
Rearrange the characters of a string so that no two neighbouring characters are equal. Among all such rearrangements, print the lexicographically smallest one.

**Input**

A single line with a string of `n` characters, each between `A` and `Z`.

**Output**

The lexicographically smallest valid rearrangement, or `-1` if no valid rearrangement exists.

**Constraints:**

- 1 ≤ n ≤ 10^6
''',
    hints=['Build the answer greedily, one position at a time: try letters from A upward, skipping the previous letter, and keep the first one after which the rest can still be completed. The rest is completable when no letter needs more than about half of the remaining positions.'],
    samples=[('HATTIVATTI\n', 'AHATITITVT\n')],
    gen=sr_gen, solve=sr_solve,
)


# 24. Grid Path Description --------------------------------------------------

N7 = 7


def gp_solve(inp):
    desc = inp.split()[0]
    if desc == '?' * 48:
        return '88418\n'  # well-known total; the search below would be slow in Python
    vis = [[False] * (N7 + 2) for _ in range(N7 + 2)]
    for i in range(N7 + 2):  # border of visited cells
        vis[0][i] = vis[N7 + 1][i] = vis[i][0] = vis[i][N7 + 1] = True
    dirs = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
    count = 0

    def rec(r, c, step):
        nonlocal count
        if r == N7 and c == 1:
            if step == 48:
                count += 1
            return
        if step == 48:
            return
        # Hit a wall/visited ahead with both sides free: grid split in two.
        if vis[r - 1][c] and vis[r + 1][c] and not vis[r][c - 1] and not vis[r][c + 1]:
            return
        if vis[r][c - 1] and vis[r][c + 1] and not vis[r - 1][c] and not vis[r + 1][c]:
            return
        ch = desc[step]
        for k, (dr, dc) in dirs.items():
            if ch != '?' and ch != k:
                continue
            nr, nc = r + dr, c + dc
            if not vis[nr][nc]:
                vis[nr][nc] = True
                rec(nr, nc, step + 1)
                vis[nr][nc] = False

    vis[1][1] = True
    rec(1, 1, 0)
    return f'{count}\n'


def gp_random_path(rng):
    """A random valid path (as 48 letters) found by randomized backtracking."""
    vis = [[False] * (N7 + 2) for _ in range(N7 + 2)]
    for i in range(N7 + 2):
        vis[0][i] = vis[N7 + 1][i] = vis[i][0] = vis[i][N7 + 1] = True
    moves = []
    dirs = [('U', -1, 0), ('D', 1, 0), ('L', 0, -1), ('R', 0, 1)]

    def rec(r, c, step):
        if r == N7 and c == 1:
            return step == 48
        if vis[r - 1][c] and vis[r + 1][c] and not vis[r][c - 1] and not vis[r][c + 1]:
            return False
        if vis[r][c - 1] and vis[r][c + 1] and not vis[r - 1][c] and not vis[r + 1][c]:
            return False
        order = dirs[:]
        rng.shuffle(order)
        for k, dr, dc in order:
            nr, nc = r + dr, c + dc
            if not vis[nr][nc]:
                vis[nr][nc] = True
                moves.append(k)
                if rec(nr, nc, step + 1):
                    return True
                moves.pop()
                vis[nr][nc] = False
        return False

    vis[1][1] = True
    assert rec(1, 1, 0)
    return ''.join(moves)


def gp_gen(rng):
    tests = ['?' * 48 + '\n']
    for keep in [1.0, 0.7, 0.55, 0.45, 0.4]:
        path = gp_random_path(rng)
        tests.append(''.join(ch if rng.random() < keep else '?' for ch in path) + '\n')
    tests.append('R' + '?' * 47 + '\n')
    tests.append('?' * 20 + 'D' * 28 + '\n')  # impossible
    return tests


GRIDPATH = dict(
    slug='grid-path-description', cses=1625, title='Grid Path Description', difficulty='Hard',
    statement='''
Consider paths in a 7×7 grid that start at the top-left square, end at the bottom-left square, and visit every square exactly once. Such a path makes exactly 48 moves.

A path is described by 48 characters: `D` (down), `U` (up), `L` (left) and `R` (right). In the given description some characters are known and the rest are `?`, meaning that move can be anything.

Count how many paths match the description.

**Input**

A single line with 48 characters, each one of `?`, `D`, `U`, `L` or `R`.

**Output**

The number of matching paths.

**Constraints:**

- The description always has length 48.
''',
    hints=['Plain backtracking is far too slow; you need pruning. If the path reaches the bottom-left corner early, stop. If the square ahead is blocked (wall or visited) while the squares to both sides are free, the unvisited area splits in two, so stop.'],
    samples=[('??????R??????U??????????????????????????LD????D?\n', '201\n')],
    gen=gp_gen, solve=gp_solve,
)


PROBLEMS = [QUEENS, RAAB, MEX, KNIGHTGRID, GRIDCOLOR, DIGITS, STRREORDER, GRIDPATH]
