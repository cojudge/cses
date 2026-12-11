import sys
# Plausible wrong solution: reduce the inner exponent modulo MOD itself
# instead of modulo MOD-1, as Fermat's theorem suggests.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    out = []
    idx = 1
    for _ in range(n):
        a = int(data[idx]); b = int(data[idx+1]); c = int(data[idx+2]); idx += 3
        out.append(str(pow(a, pow(b, c, MOD), MOD)))
    sys.stdout.write("\n".join(out) + "\n")
