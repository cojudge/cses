import java.io.*;
import java.util.*;

/** Reference solution: Room Allocation (CSES 1164). */
public class Main {
    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static long nl() throws IOException {
        int b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = false;
        if (b == '-') { neg = true; b = in.read(); }
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
    static int ni() throws IOException { return (int) nl(); }

    public static void main(String[] args) throws IOException {
        int n = ni();
        int[] a = new int[n], b = new int[n];
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) { a[i] = ni(); b[i] = ni(); idx[i] = i; }
        Arrays.sort(idx, (p, q) -> Integer.compare(a[p], a[q]));
        PriorityQueue<long[]> busy = new PriorityQueue<>((p, q) -> Long.compare(p[0], q[0]));  // {departure, room}
        int[] room = new int[n];
        int rooms = 0;
        for (int t = 0; t < n; t++) {
            int i = idx[t];
            if (!busy.isEmpty() && busy.peek()[0] < a[i]) {
                long[] free = busy.poll();
                room[i] = (int) free[1];
                free[0] = b[i];
                busy.add(free);
            } else {
                room[i] = ++rooms;
                busy.add(new long[]{b[i], room[i]});
            }
        }
        StringBuilder sb = new StringBuilder();
        sb.append(rooms).append('\n');
        for (int i = 0; i < n; i++) sb.append(room[i]).append(i + 1 < n ? ' ' : '\n');
        System.out.print(sb);
    }
}
