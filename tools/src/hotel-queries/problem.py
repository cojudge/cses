DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` hotels. Hotel `i` currently has `h[i]` free rooms. Groups of tourists arrive one after another; group `j` needs `r[j]` rooms and all its members must stay in the same hotel.

Each group is assigned to the first (smallest-numbered) hotel that has at least as many free rooms as the group needs. The group's rooms are then taken, reducing that hotel's free rooms. If no hotel can accommodate a group, nothing is assigned to it.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `h[1], ..., h[n]`.
- The third line contains `m` integers `r[1], ..., r[m]`.

**Output**

The hotel assigned to each group, separated by spaces. Print `0` for a group that cannot be assigned.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ h[i], r[i] ≤ 10^9
'''

HINTS = ['A segment tree storing the maximum free rooms in each segment can find the leftmost hotel with at least r free rooms.', 'After assigning, decrease that leaf and refresh the O(log n) ancestors.']

SAMPLES = [('8 5\n3 2 4 1 5 5 2 6\n4 4 7 1 1\n', '3 5 0 1 1\n')]


def gen(rng):
    def case(n, m, hi, rhi=None):
        if rhi is None:
            rhi = hi
        h = [rng.randint(1, hi) for _ in range(n)]
        r = [rng.randint(1, rhi) for _ in range(m)]
        return f'{n} {m}\n' + ' '.join(map(str, h)) + '\n' + ' '.join(map(str, r)) + '\n'
    return [
        '1 2\n5\n5 6\n',
        '5 6\n3 3 3 3 3\n3 3 3 3 3 1\n',
        '6 5\n1 2 3 4 5 6\n6 5 4 3 2\n',
        '6 5\n6 5 4 3 2 1\n1 2 3 4 6\n',
        '4 5\n1000000000 1000000000 1000000000 1000000000\n1000000000 1000000000 1000000000 1000000000 1000000000\n',
        case(10, 10, 20),
        case(8000, 8000, 100),
        '200000 200000\n' + ' '.join(str(i) for i in range(1, 200001)) + '\n' + (' '.join(['200000'] * 200000)) + '\n',
    ]
