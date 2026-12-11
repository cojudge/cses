import sys
import heapq


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        a, b, c = int(data[2 + 3 * i]), int(data[3 + 3 * i]), int(data[4 + 3 * i])
        adj[a].append((b, c))

    # State (city, used): used = 0 before the coupon, 1 after. Index = 2 * city + used.
    INF = float('inf')
    dist = [INF] * (2 * n + 2)
    dist[2 * 1] = 0
    heap = [(0, 2 * 1)]
    while heap:
        d, state = heapq.heappop(heap)
        if d > dist[state]:
            continue
        city, used = divmod(state, 2)
        for nxt, price in adj[city]:
            # pay full price, coupon status unchanged
            target = 2 * nxt + used
            if d + price < dist[target]:
                dist[target] = d + price
                heapq.heappush(heap, (d + price, target))
            # use the coupon on this flight
            if not used:
                target = 2 * nxt + 1
                cost = d + price // 2
                if cost < dist[target]:
                    dist[target] = cost
                    heapq.heappush(heap, (cost, target))
    sys.stdout.write(f'{min(dist[2 * n], dist[2 * n + 1])}\n')


main()
