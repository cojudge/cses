import sys


def main():
    n = int(sys.stdin.buffer.read())
    # Greedy "prefer one" construction: start with n zeros, then append 1 whenever the
    # resulting n-bit window is new, else 0. It produces a de Bruijn sequence.
    total = 1 << n
    mask = total - 1
    seen = bytearray(total)
    seen[0] = 1
    bits = ['0'] * n
    window = 0
    for _ in range(total - 1):
        one = ((window << 1) | 1) & mask
        if not seen[one]:
            window = one
            bits.append('1')
        else:
            window = (window << 1) & mask
            bits.append('0')
        seen[window] = 1
    sys.stdout.write(''.join(bits) + '\n')


main()
