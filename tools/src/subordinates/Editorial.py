import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]

    # children[boss] = employees reporting directly to boss.
    children = [[] for _ in range(n + 1)]
    for employee, boss in enumerate(data[1:1 + n - 1], start=2):
        children[boss].append(employee)

    # Visit order from the general director downwards (iterative, so a
    # chain-shaped hierarchy of depth n is no problem).
    order = []
    stack = [1]
    while stack:
        u = stack.pop()
        order.append(u)
        stack.extend(children[u])

    # Process bottom-up: subtree[u] counts u and everyone below u.
    subtree = [1] * (n + 1)
    for u in reversed(order):
        for child in children[u]:
            subtree[u] += subtree[child]

    # Subordinates are everyone in the subtree except the employee themself.
    sys.stdout.write(' '.join(str(subtree[i] - 1) for i in range(1, n + 1)) + '\n')


main()
