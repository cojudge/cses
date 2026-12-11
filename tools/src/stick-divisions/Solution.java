import java.io.*;
import java.util.PriorityQueue;

/** Reference solution: Stick Divisions (CSES 1161), Huffman merging. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        long x = nextLong(in);
        int n = nextInt(in);
        PriorityQueue<Long> heap = new PriorityQueue<>();
        for (int i = 0; i < n; i++) heap.offer(nextLong(in));

        long cost = 0;
        while (heap.size() > 1) {
            long a = heap.poll();
            long b = heap.poll();
            cost += a + b;
            heap.offer(a + b);
        }
        System.out.println(cost);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
