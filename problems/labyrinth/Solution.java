import java.io.*;
import java.util.*;

/** Reference solution: Labyrinth (CSES 1193). BFS from A, parent directions, rebuild path from B. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int total = n * m, start = -1, end = -1;
        boolean[] open = new boolean[total];
        for (int i = 0; i < total; i++) {
            int b = in.read();
            while (b != '.' && b != '#' && b != 'A' && b != 'B') b = in.read();
            open[i] = b != '#';
            if (b == 'A') start = i;
            if (b == 'B') end = i;
        }
        // dir[c]: 0 = unvisited, 1..4 = move used to enter c (U, D, L, R), 5 = start
        byte[] dir = new byte[total];
        int[] queue = new int[total];
        int head = 0, tail = 0;
        queue[tail++] = start;
        dir[start] = 5;
        while (head < tail && dir[end] == 0) {
            int c = queue[head++], r = c / m, col = c % m;
            if (r > 0 && open[c - m] && dir[c - m] == 0) { dir[c - m] = 1; queue[tail++] = c - m; }
            if (r < n - 1 && open[c + m] && dir[c + m] == 0) { dir[c + m] = 2; queue[tail++] = c + m; }
            if (col > 0 && open[c - 1] && dir[c - 1] == 0) { dir[c - 1] = 3; queue[tail++] = c - 1; }
            if (col < m - 1 && open[c + 1] && dir[c + 1] == 0) { dir[c + 1] = 4; queue[tail++] = c + 1; }
        }
        if (dir[end] == 0) { System.out.println("NO"); return; }
        StringBuilder path = new StringBuilder();
        int c = end;
        while (c != start) {
            switch (dir[c]) {
                case 1: path.append('U'); c += m; break;
                case 2: path.append('D'); c -= m; break;
                case 3: path.append('L'); c += 1; break;
                default: path.append('R'); c -= 1; break;
            }
        }
        path.reverse();
        System.out.print("YES\n" + path.length() + "\n" + path + "\n");
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
