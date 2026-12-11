#!/usr/bin/env python3
"""Write problems/<slug>/solution.md (editorial + Python) and Solution.py.

The Python in each editorial is a complete stdin/stdout program and is
verified with `cojudge run` and `cojudge submit` (python3, CPython).
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

E = {}

E['weird-algorithm'] = dict(
    approach='Simulate the process exactly as described, collecting every value of `n` until it reaches 1, and print them in one line. Python integers never overflow, but in fixed-width languages note that values exceed 2^31 (starting from 113383, for example), so a 64-bit type is needed.',
    time='O(L), where L is the length of the sequence (a few hundred steps for n ≤ 10^6)', space='O(L)',
    code=r'''
def main():
    n = int(input())
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    print(' '.join(map(str, seq)))

main()
''')

E['missing-number'] = dict(
    approach='The numbers 1..n sum to n(n+1)/2. Subtracting the sum of the n − 1 given numbers leaves exactly the missing one. (XOR-ing everything works too and avoids large sums in fixed-width languages.)',
    time='O(n)', space='O(n) for reading the input (O(1) extra)',
    code=r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    print(n * (n + 1) // 2 - sum(map(int, data[1:n])))

main()
''')

E['repetitions'] = dict(
    approach='Scan the string once, keeping the length of the current run of equal characters and the longest run seen so far. A run resets to 1 whenever the character changes. In Python, `itertools.groupby` does the run splitting in C, which keeps it fast for 10^6 characters.',
    time='O(n)', space='O(n) for the input string',
    code=r'''
import sys
from itertools import groupby

def main():
    s = sys.stdin.readline().strip()
    print(max(sum(1 for _ in g) for _, g in groupby(s)))

main()
''')

E['increasing-array'] = dict(
    approach='Process the array left to right while tracking the largest value so far. An element smaller than that maximum must be raised to it, costing `max − x` moves; otherwise it becomes the new maximum. Raising an element higher than needed never helps, so this greedy choice is optimal. The total can reach about 2·10^14.',
    time='O(n)', space='O(n) for reading the input (O(1) extra)',
    code=r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    cur = int(data[1])
    moves = 0
    for t in data[2:n + 1]:
        x = int(t)
        if x < cur:
            moves += cur - x
        else:
            cur = x
    print(moves)

main()
''')

E['permutations'] = dict(
    approach='Print all even numbers in increasing order, then all odd numbers. Inside each half neighbours differ by 2, and at the junction the largest even number meets 1, which differs by at least 3 once n ≥ 4. For n = 1 the answer is just `1`; for n = 2 and n = 3 every arrangement has two consecutive numbers side by side, so print `NO SOLUTION`.',
    time='O(n)', space='O(n)',
    code=r'''
def main():
    n = int(input())
    if n in (2, 3):
        print("NO SOLUTION")
        return
    print(' '.join(map(str, list(range(2, n + 1, 2)) + list(range(1, n + 1, 2)))))

main()
''')

E['number-spiral'] = dict(
    approach='Cell (y, x) lies on layer z = max(y, x), which contains the numbers (z−1)²+1 through z². On an even layer the numbers run down the column x = z from the top and then left along row y = z, ending at z² in the corner (z, 1); on an odd layer the direction is reversed. So for even z: if y = z the answer is z² − x + 1, otherwise (z−1)² + y; for odd z: if x = z it is z² − y + 1, otherwise (z−1)² + x.',
    time='O(t)', space='O(t) for the output',
    code=r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    out = []
    for i in range(t):
        y = int(data[1 + 2 * i])
        x = int(data[2 + 2 * i])
        z = max(y, x)
        if z % 2 == 0:
            v = z * z - x + 1 if y == z else (z - 1) * (z - 1) + y
        else:
            v = z * z - y + 1 if x == z else (z - 1) * (z - 1) + x
        out.append(v)
    sys.stdout.write('\n'.join(map(str, out)) + '\n')

main()
''')

E['two-knights'] = dict(
    approach='On a k × k board there are k²(k²−1)/2 ways to place two knights. Two knights attack each other exactly when they occupy opposite corners of a 2×3 or 3×2 rectangle; each such rectangle contains 2 attacking pairs and there are 2(k−1)(k−2) rectangles, so subtract 4(k−1)(k−2).',
    time='O(n)', space='O(n) for the output',
    code=r'''
def main():
    n = int(input())
    out = []
    for k in range(1, n + 1):
        sq = k * k
        out.append(sq * (sq - 1) // 2 - 4 * (k - 1) * (k - 2))
    print('\n'.join(map(str, out)))

main()
''')

E['two-sets'] = dict(
    approach='The total n(n+1)/2 must be even, otherwise print `NO`. If it is even, let the target be half the total and go from n down to 1, putting each number into the first set while it still fits under the remaining target. Because every value from 1 up to the remainder is still available, the greedy always lands exactly on the target.',
    time='O(n)', space='O(n)',
    code=r'''
import sys

def main():
    n = int(input())
    total = n * (n + 1) // 2
    if total % 2:
        print("NO")
        return
    target = total // 2
    first, second = [], []
    for x in range(n, 0, -1):
        if x <= target:
            first.append(x)
            target -= x
        else:
            second.append(x)
    sys.stdout.write("YES\n%d\n%s\n%d\n%s\n" % (
        len(first), ' '.join(map(str, first)), len(second), ' '.join(map(str, second))))

main()
''')

E['bit-strings'] = dict(
    approach='Each of the n positions is independently 0 or 1, so there are 2^n bit strings. Compute it modulo 10^9 + 7 with fast modular exponentiation (Python\'s three-argument `pow`).',
    time='O(log n)', space='O(1)',
    code=r'''
def main():
    n = int(input())
    print(pow(2, n, 10**9 + 7))

main()
''')

E['trailing-zeros'] = dict(
    approach='Each trailing zero needs a factor 10 = 2 · 5, and n! has far more factors of 2 than of 5, so count the factors of 5: ⌊n/5⌋ numbers contribute one, ⌊n/25⌋ contribute a second, ⌊n/125⌋ a third, and so on.',
    time='O(log n)', space='O(1)',
    code=r'''
def main():
    n = int(input())
    count = 0
    p = 5
    while p <= n:
        count += n // p
        p *= 5
    print(count)

main()
''')

E['coin-piles'] = dict(
    approach='Suppose we do x moves of type (1, 2) and y moves of type (2, 1). Then a = x + 2y and b = 2x + y, so a + b = 3(x + y) must be divisible by 3, and x, y ≥ 0 means neither pile may exceed twice the other (2a ≥ b and 2b ≥ a). These conditions are also sufficient.',
    time='O(t)', space='O(t) for the output',
    code=r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    out = []
    for i in range(t):
        a = int(data[1 + 2 * i])
        b = int(data[2 + 2 * i])
        ok = (a + b) % 3 == 0 and 2 * a >= b and 2 * b >= a
        out.append("YES" if ok else "NO")
    sys.stdout.write('\n'.join(out) + '\n')

main()
''')

E['palindrome-reorder'] = dict(
    approach='Count each letter. A palindrome is possible only if at most one letter has an odd count. Build the left half by writing each letter count // 2 times, put the odd letter (if any) in the middle, and mirror the left half on the right.',
    time='O(n)', space='O(n)',
    code=r'''
import sys
from collections import Counter

def main():
    s = sys.stdin.readline().strip()
    cnt = Counter(s)
    odd = [ch for ch, c in cnt.items() if c % 2]
    if len(odd) > 1:
        print("NO SOLUTION")
        return
    half = ''.join(ch * (cnt[ch] // 2) for ch in sorted(cnt))
    print(half + (odd[0] if odd else '') + half[::-1])

main()
''')

E['gray-code'] = dict(
    approach='The reflected binary Gray code works: the i-th code word is i XOR (i >> 1). Going from i to i + 1 flips the lowest zero bit of i and all ones below it, and XOR-ing with the shifted value cancels all of those flips but one, so consecutive words differ in exactly one bit, and the map is a bijection on n-bit numbers.',
    time='O(n · 2^n)', space='O(n · 2^n) for the output',
    code=r'''
import sys

def main():
    n = int(input())
    fmt = '0%db' % n
    sys.stdout.write('\n'.join(format(i ^ (i >> 1), fmt) for i in range(1 << n)) + '\n')

main()
''')

E['tower-of-hanoi'] = dict(
    approach='To move k disks from stack a to stack c, first move the top k − 1 disks to the spare stack b, then move the largest disk to c, then move the k − 1 disks from b onto it. This takes 2^k − 1 moves, which is optimal: the largest disk must move at least once, and before that everything else has to be out of the way.',
    time='O(2^n)', space='O(2^n) for the output (recursion depth n)',
    code=r'''
import sys

def main():
    n = int(input())
    moves = []

    def solve(k, a, b, c):
        if k == 0:
            return
        solve(k - 1, a, c, b)
        moves.append("%d %d" % (a, c))
        solve(k - 1, b, a, c)

    solve(n, 1, 2, 3)
    sys.stdout.write("%d\n%s\n" % (len(moves), '\n'.join(moves)))

main()
''')

E['creating-strings'] = dict(
    approach='With n ≤ 8 there are at most 8! = 40320 arrangements, so generate them all, remove duplicates with a set, and sort. (In C++, `std::next_permutation` on the sorted string produces exactly the distinct permutations in order.)',
    time='O(n! · n log(n!))', space='O(n! · n)',
    code=r'''
from itertools import permutations

def main():
    s = input().strip()
    res = sorted(set(''.join(p) for p in permutations(s)))
    print(len(res))
    print('\n'.join(res))

main()
''')

E['apple-division'] = dict(
    approach='With n ≤ 20 we can try every way to choose the first group. Build the list of all subset sums by doubling: start from [0] and, for each weight, append every existing sum plus that weight. The answer is the minimum of |total − 2·s| over all subset sums s.',
    time='O(2^n)', space='O(2^n)',
    code=r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    w = list(map(int, data[1:n + 1]))
    total = sum(w)
    sums = [0]
    for x in w[:-1]:  # the last apple can stay in the second group (symmetry)
        sums += [s + x for s in sums]
    print(min(abs(total - 2 * s) for s in sums))

main()
''')

E['chessboard-and-queens'] = dict(
    approach='Place queens row by row with backtracking. Keep three sets of used lines: columns, "/" diagonals (r + c) and "\\" diagonals (r − c). In each row try every free, unreserved square whose column and diagonals are unused, recurse, and undo. Count the placements that reach row 8.',
    time='O(8!) in the worst case (small in practice)', space='O(1)',
    code=r'''
import sys

def main():
    board = sys.stdin.read().split()
    cols = [False] * 8
    d1 = [False] * 15
    d2 = [False] * 15
    count = 0

    def place(r):
        nonlocal count
        if r == 8:
            count += 1
            return
        row = board[r]
        for c in range(8):
            if row[c] == '.' and not cols[c] and not d1[r + c] and not d2[r - c + 7]:
                cols[c] = d1[r + c] = d2[r - c + 7] = True
                place(r + 1)
                cols[c] = d1[r + c] = d2[r - c + 7] = False

    place(0)
    print(count)

main()
''')

E['raab-game-i'] = dict(
    approach='Both players play cards summing to the same total, so if one player wins some rounds the other must win some too: it is impossible when exactly one of a, b is zero, or when a + b > n. Otherwise use the first k = a + b rounds for a shifted pairing: the first player plays 1..k in order, the second player plays a+1..k first (winning b rounds) and then 1..a (losing a rounds); all remaining cards are played against equal cards.',
    time='O(t · n)', space='O(n)',
    code=r'''
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    out = []
    for i in range(t):
        n, a, b = data[1 + 3 * i: 4 + 3 * i]
        if a + b > n or (a == 0) != (b == 0):
            out.append("NO")
            continue
        k = a + b
        first = list(range(1, n + 1))
        second = list(range(a + 1, k + 1)) + list(range(1, a + 1)) + list(range(k + 1, n + 1))
        out.append("YES")
        out.append(' '.join(map(str, first)))
        out.append(' '.join(map(str, second)))
    sys.stdout.write('\n'.join(out) + '\n')

main()
''')

E['mex-grid-construction'] = dict(
    approach='Simulating the rule directly is fast enough for n ≤ 100, but there is a neat closed form: the value at row i, column j (both from 0) is i XOR j. This is the classic result for the game of Nim with two piles, where each position\'s value is the mex of the values reachable along its row and column.',
    time='O(n²)', space='O(n²) for the output',
    code=r'''
def main():
    n = int(input())
    print('\n'.join(' '.join(str(i ^ j) for j in range(n)) for i in range(n)))

main()
''')

E['knight-moves-grid'] = dict(
    approach='Run a breadth-first search from the top-left square. Every square is reached for the first time along a shortest sequence of knight moves, so the BFS distances are the answers. Store the board as a flat array and use fast output, since there are up to 10^6 numbers to print.',
    time='O(n²)', space='O(n²)',
    code=r'''
import sys

def main():
    n = int(input())
    dist = [-1] * (n * n)
    dist[0] = 0
    queue = [0]
    moves = ((1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1))
    head = 0
    while head < len(queue):
        cur = queue[head]
        head += 1
        r, c = divmod(cur, n)
        d = dist[cur] + 1
        for dr, dc in moves:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < n and 0 <= nc < n:
                idx = nr * n + nc
                if dist[idx] < 0:
                    dist[idx] = d
                    queue.append(idx)
    sys.stdout.write('\n'.join(' '.join(map(str, dist[r * n:(r + 1) * n])) for r in range(n)) + '\n')

main()
''')

E['grid-coloring-i'] = dict(
    approach='Colour the grid like a chessboard: cells where row + column is even use letters from {A, B} and the other cells use {C, D}. Neighbouring cells then always come from different pairs, so they can never match, and each cell can pick whichever letter of its pair differs from its original letter. So an answer always exists.',
    time='O(n · m)', space='O(n · m)',
    code=r'''
import sys

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    out = []
    for i in range(n):
        row = data[2 + i]
        line = []
        for j in range(m):
            pair = 'AB' if (i + j) % 2 == 0 else 'CD'
            line.append(pair[0] if row[j] != pair[0] else pair[1])
        out.append(''.join(line))
    sys.stdout.write('\n'.join(out) + '\n')

main()
''')

E['digit-queries'] = dict(
    approach='Skip whole blocks of numbers with the same length: there are 9 one-digit numbers (9 digits), 90 two-digit numbers (180 digits), 900 three-digit numbers, and so on. Once k falls inside the block of length-L numbers, the number containing position k is start + (k − 1) // L and the digit is at index (k − 1) % L of that number.',
    time='O(q · log k)', space='O(1)',
    code=r'''
import sys

def digit_at(k):
    length, count, start = 1, 9, 1
    while k > length * count:
        k -= length * count
        length += 1
        count *= 10
        start *= 10
    number = start + (k - 1) // length
    return str(number)[(k - 1) % length]

def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    sys.stdout.write('\n'.join(digit_at(int(x)) for x in data[1:q + 1]) + '\n')

main()
''')

E['string-reorder'] = dict(
    approach='Build the answer greedily from left to right: at each position, try the letters from A to Z (skipping the previous letter) and take the first one after which the rest can still be completed. With r letters left and the just-placed letter c unable to come next, completion is possible exactly when no letter appears more than ⌈r/2⌉ times and c itself appears at most ⌊r/2⌋ times. If the counts already fail this check at the start, print -1.',
    time='O(26 · n) checks, each using a max over 26 counts', space='O(n)',
    code=r'''
import sys

def main():
    s = sys.stdin.readline().strip()
    n = len(s)
    cnt = [0] * 26
    for ch in s:
        cnt[ord(ch) - 65] += 1
    if max(cnt) * 2 > n + 1:
        print(-1)
        return
    out = []
    prev = -1
    for pos in range(n):
        rem = n - pos - 1
        for c in range(26):
            if cnt[c] == 0 or c == prev:
                continue
            cnt[c] -= 1
            if cnt[c] * 2 <= rem and max(cnt) * 2 <= rem + 1:
                break
            cnt[c] += 1
        else:
            print(-1)
            return
        out.append(chr(65 + c))
        prev = c
    print(''.join(out))

main()
''')

E['grid-path-description'] = dict(
    approach='Backtrack over the path, moving only in directions the description allows, and prune hard. (1) If the path reaches the bottom-left corner before step 48, stop. (2) If the square straight ahead is blocked (wall or visited) while the squares to both sides are free, the unvisited squares are split into two regions that cannot both be visited, so stop. (3) Look at the free neighbours of the current square (other than the corner): one with no free neighbour of its own can never be visited, so stop; one with exactly one free neighbour is a dead end unless we step into it right now, so that move is forced, and two such squares mean failure. A border of "visited" cells around the 7×7 grid removes all bounds checks. With these rules even the all-`?` description (88418 paths) takes only a couple of seconds in CPython.',
    time='Exponential, but heavily pruned', space='O(48) recursion depth',
    code=r'''
import sys

def main():
    desc = sys.stdin.readline().strip()
    W = 9
    vis = [True] * (W * W)
    for r in range(1, 8):
        for c in range(1, 8):
            vis[r * W + c] = False
    step_of = {'U': -W, 'D': W, 'L': -1, 'R': 1}
    allowed = [frozenset(step_of.values()) if ch == '?' else frozenset([step_of[ch]]) for ch in desc]
    DIRS = (-W, W, -1, 1)
    target = 7 * W + 1
    count = 0

    def go(p, step):
        nonlocal count
        if p == target:
            if step == 48:
                count += 1
            return
        up, down, left, right = vis[p - W], vis[p + W], vis[p - 1], vis[p + 1]
        if up and down and not left and not right:
            return
        if left and right and not up and not down:
            return
        # A free neighbour (other than the target) with exactly one free
        # neighbour of its own must be entered next; two such cells, or one
        # with none, mean a dead end.
        forced = 0
        for d in DIRS:
            q = p + d
            if not vis[q] and q != target:
                free = (not vis[q - W]) + (not vis[q + W]) + (not vis[q - 1]) + (not vis[q + 1])
                if free == 0:
                    return
                if free == 1:
                    if forced:
                        return
                    forced = d
        options = (forced,) if forced else DIRS
        allow = allowed[step]
        for d in options:
            if d in allow:
                q = p + d
                if not vis[q]:
                    vis[q] = True
                    go(q, step + 1)
                    vis[q] = False

    vis[W + 1] = True
    go(W + 1, 0)
    print(count)

main()
''')


TEMPLATE = '''## Approach

{approach}

## Complexity Analysis

- **Time Complexity:** {time}
- **Space Complexity:** {space}

## Implementation

```python
{code}
```
'''


def main():
    for slug, e in E.items():
        d = os.path.join(ROOT, 'problems', slug)
        assert os.path.isdir(d), slug
        code = e['code'].strip('\n')
        with open(os.path.join(d, 'solution.md'), 'w', newline='\n') as f:
            f.write(TEMPLATE.format(approach=e['approach'], time=e['time'], space=e['space'], code=code))
        with open(os.path.join(d, 'Solution.py'), 'w', newline='\n') as f:
            f.write(code + '\n')
    print(f'wrote {len(E)} editorials')


if __name__ == '__main__':
    main()
