DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A stick of length `x` must be divided into `n` pieces with given lengths `d[1], ..., d[n]` summing to `x`. Cutting a stick into two pieces costs the length of the stick being cut. What is the minimum total cost of all cuts needed to obtain exactly those pieces (cuts may be made in any order, at the division points)?

**Input**

- The first line contains `x` and `n`.
- The second line contains `n` integers `d[1], ..., d[n]`.

**Output**

Print the minimum total cost.

**Constraints:**

- 1 ≤ x ≤ 10^9
- 1 ≤ n ≤ 2·10^5
- the piece lengths sum to `x`
'''

HINTS = ['Reverse the process: merging two sticks costs their total length. Always merge the two shortest available sticks first (Huffman’s greedy rule).']

SAMPLES = [('8 3\n2 3 3\n', '13\n')]


def gen(rng):
    def make(pieces):
        return f"{sum(pieces)} {len(pieces)}\n" + ' '.join(map(str, pieces)) + "\n"

    tests = [
        make([8]),
        make([2, 3, 3]),
        make([1, 1, 1, 1]),
        make([10, 10, 10, 10]),
        make([1] * 100),
    ]
    tests.append(make([rng.randint(1, 10) for _ in range(1000)]))
    # One maximum-size test: n = 2·10^5 pieces of length at most 5000,
    # so the total length stays within the bound x <= 10^9.
    tests.append(make([rng.randint(1, 100) for _ in range(60000)]))
    return tests


def solve(inp):
    import heapq

    data = list(map(int, inp.split()))
    n = data[1]
    heap = data[2:2 + n]
    heapq.heapify(heap)
    cost = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost += a + b
        heapq.heappush(heap, a + b)
    return f'{cost}\n'
