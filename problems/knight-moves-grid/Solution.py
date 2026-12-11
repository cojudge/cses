import sys

def main():
    n = int(input())
    dist = [-1] * (n * n)
    dist[0] = 0
    queue = [0]
    moves = ((1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1))
    head = 0
    while head < len(queue):
        cur = queue[head]
        head += 1
        r, c = divmod(cur, n)
        d = dist[cur] + 1
        for dr, dc in moves:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < n and 0 <= nc < n:
                idx = nr * n + nc
                if dist[idx] < 0:
                    dist[idx] = d
                    queue.append(idx)
    sys.stdout.write('\n'.join(' '.join(map(str, dist[r * n:(r + 1) * n])) for r in range(n)) + '\n')

main()
