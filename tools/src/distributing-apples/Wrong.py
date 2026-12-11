import sys
# Plausible wrong solution: treat the apples as distinct, giving each
# apple n independent choices, i.e. n^m distributions.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if len(data) >= 2:
    n = int(data[0]); m = int(data[1])
    sys.stdout.write(str(pow(n, m, MOD)) + "\n")
