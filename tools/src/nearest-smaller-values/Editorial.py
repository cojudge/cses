import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    values = [int(v) for v in data[1:1 + n]]

    stack = []                      # indices whose values are strictly increasing
    answer = []
    for i, value in enumerate(values):
        while stack and values[stack[-1]] >= value:
            stack.pop()             # cannot be the nearest smaller value of this or any later element
        answer.append(stack[-1] + 1 if stack else 0)
        stack.append(i)
    print(' '.join(map(str, answer)))


main()
