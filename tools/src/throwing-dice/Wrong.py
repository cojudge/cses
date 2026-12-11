import sys
# Plausible wrong solution: recurrence f[s] = f[s-1] + f[s-6] only,
# forgetting the outcomes 2..5 of the last throw. Matrix exponentiation
# keeps it fast even for huge n.
MOD = 1000000007
SIZE = 6
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    def mat_mul(A, B):
        out = [[0]*SIZE for _ in range(SIZE)]
        for i in range(SIZE):
            for k in range(SIZE):
                if A[i][k]:
                    for j in range(SIZE):
                        out[i][j] = (out[i][j] + A[i][k]*B[k][j]) % MOD
        return out
    def mat_pow(M, e):
        R = [[1 if i == j else 0 for j in range(SIZE)] for i in range(SIZE)]
        while e > 0:
            if e & 1:
                R = mat_mul(R, M)
            M = mat_mul(M, M)
            e >>= 1
        return R
    T = [[0]*SIZE for _ in range(SIZE)]
    T[0][0] = 1
    T[0][5] = 1
    for i in range(1, SIZE):
        T[i][i-1] = 1
    sys.stdout.write(str(mat_pow(T, n)[0][0]) + "\n")
