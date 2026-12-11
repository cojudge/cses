import sys
# Plausible wrong solution: n! arrangements, forgetting that swapping
# identical letters does not create a new string.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n = len(data[0])
    ans = 1
    for i in range(2, n + 1):
        ans = ans * i % MOD
    sys.stdout.write(str(ans) + "\n")
