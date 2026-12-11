import heapq
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    n = int(data[1])
    heap = [int(v) for v in data[2:2 + n]]
    heapq.heapify(heap)

    # Reverse view: building the stick from its pieces by repeatedly
    # joining two sticks costs the joined length. Always joining the
    # two shortest sticks first (Huffman greedy) is optimal.
    cost = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost += a + b
        heapq.heappush(heap, a + b)

    sys.stdout.write(str(cost) + "\n")


main()
