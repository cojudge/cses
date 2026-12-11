import sys

def digit_at(k):
    length, count, start = 1, 9, 1
    while k > length * count:
        k -= length * count
        length += 1
        count *= 10
        start *= 10
    number = start + (k - 1) // length
    return str(number)[(k - 1) % length]

def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    sys.stdout.write('\n'.join(digit_at(int(x)) for x in data[1:q + 1]) + '\n')

main()
