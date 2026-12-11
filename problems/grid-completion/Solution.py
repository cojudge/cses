import sys

MOD = 10**9 + 7


def main():
    tokens = sys.stdin.buffer.read().split()
    n = int(tokens[0])
    grid = [row.decode() for row in tokens[1:1 + n]]

    row_a = [False] * n; row_b = [False] * n; col_a = [False] * n; col_b = [False] * n
    for i, row in enumerate(grid):
        for j, ch in enumerate(row):
            if ch == 'A':
                row_a[i] = col_a[j] = True
            elif ch == 'B':
                row_b[i] = col_b[j] = True

    free_a = row_a.count(False)                                   # rows still needing an A
    free_b = row_b.count(False)
    empty_rows = sum(1 for i in range(n) if not row_a[i] and not row_b[i])
    empty_cols = sum(1 for j in range(n) if not col_a[j] and not col_b[j])
    # placed letters that the other permutation could still land on
    a_targets = sum(1 for i, row in enumerate(grid) for j, ch in enumerate(row)
                    if ch == 'A' and not row_b[i] and not col_b[j])
    b_targets = sum(1 for i, row in enumerate(grid) for j, ch in enumerate(row)
                    if ch == 'B' and not row_a[i] and not col_a[j])

    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow(fact[n], MOD - 2, MOD)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD

    def binom(a, b):
        return 0 if b < 0 or b > a else fact[a] * inv_fact[b] % MOD * inv_fact[a - b] % MOD

    def completions(free, targets):
        # permutations of `free` rows, inclusion-exclusion over `targets` forbidden squares
        total = 0
        for y in range(min(free, targets) + 1):
            term = binom(targets, y) * fact[free - y] % MOD
            total += -term if y % 2 else term
        return total % MOD

    answer = 0
    for k in range(min(empty_rows, empty_cols) + 1):
        doubled = binom(empty_rows, k) * binom(empty_cols, k) % MOD * fact[k] % MOD
        term = doubled * completions(free_a - k, b_targets) % MOD * completions(free_b - k, a_targets) % MOD
        answer += -term if k % 2 else term
    sys.stdout.write(f'{answer % MOD}\n')


main()
