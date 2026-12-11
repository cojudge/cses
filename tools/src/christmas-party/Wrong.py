import sys
# Plausible wrong solution: all n! distributions of the gifts, forgetting
# the condition that nobody may receive their own gift.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    ans = 1
    for i in range(2, n + 1):
        ans = ans * i % MOD
    sys.stdout.write(str(ans) + "\n")
