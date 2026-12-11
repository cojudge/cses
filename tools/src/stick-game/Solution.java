import java.io.*;

/** Reference solution: Stick Game (CSES 1729). Subtraction-game DP. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int k = nextInt(in);
        int[] p = new int[k];
        for (int i = 0; i < k; i++) p[i] = nextInt(in);

        // win[s] = whether the player to move wins with s sticks.
        // win[0] stays false: no sticks means no move, a losing position.
        boolean[] win = new boolean[n + 1];
        StringBuilder sb = new StringBuilder(n);
        for (int s = 1; s <= n; s++) {
            for (int move : p) {
                if (move <= s && !win[s - move]) { win[s] = true; break; }
            }
            sb.append(win[s] ? 'W' : 'L');
        }
        System.out.println(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
