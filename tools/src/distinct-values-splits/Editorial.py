import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]

    # dp[i] counts the valid splits of the first i elements and
    # pref[i] is the running sum dp[0] + ... + dp[i]. A sliding
    # window keeps the smallest left border L such that x[L..i] has
    # distinct values; the last segment may start anywhere in
    # L..i, so dp[i] is the sum of dp[L-1..i-1], read off pref.
    pref = [0] * (n + 1)
    pref[0] = 1
    last_pos = {}
    left = 1
    dpi = 0
    for i in range(1, n + 1):
        x = xs[i - 1]
        if x in last_pos:
            left = max(left, last_pos[x] + 1)
        last_pos[x] = i
        dpi = (pref[i - 1] - (pref[left - 2] if left >= 2 else 0)) % MOD
        pref[i] = (pref[i - 1] + dpi) % MOD

    sys.stdout.write(str(dpi) + "\n")


main()
