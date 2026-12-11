DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are building a tower that is 2 units wide and `n` units tall out of rectangular blocks with integer sizes, with an unlimited supply of blocks. The finished tower must be a solid 2 × n rectangle with no gaps, and blocks may not be cut (a block can be 1 × 1, 1 × 2, 2 × 1, 2 × 3 and so on, and every block must be axis aligned). Two towers are different if their layouts of blocks differ; mirrored or rotated layouts that look different count separately.

For each test, count the possible towers modulo 10^9+7.

**Input**

- The first line contains `t`, the number of tests.
- Each of the next `t` lines contains one integer `n`: the height of the tower.

**Output**

For each test print the number of towers modulo 10^9+7.

**Constraints:**

- 1 ≤ t ≤ 100
- 1 ≤ n ≤ 10^6
'''

HINTS = ['Look at the top row of the tower: either one block spans both columns, or two separate blocks stand side by side. Track these two situations as two DP states.']

SAMPLES = [('3\n2\n6\n1337\n', '8\n2864\n640403945\n')]


def gen(rng):
    tests = ['1\n1\n', '1\n2\n', '4\n1\n2\n3\n4\n']
    tests.append('10\n' + '\n'.join(str(i) for i in range(5, 15)) + '\n')
    tests.append('100\n' + '\n'.join(str(rng.randint(1, 1000)) for _ in range(100)) + '\n')
    tests.append('100\n' + '\n'.join(str(rng.randint(1, 10**6)) for _ in range(100)) + '\n')
    tests.append('100\n' + '\n'.join(str(10**6 - i) for i in range(100)) + '\n')
    return tests
