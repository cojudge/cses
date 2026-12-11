import java.io.*;
import java.util.*;

/** Reference solution: Cut and Paste (CSES 2072). Implicit treap by position. */
public class Main {
    // Implicit treap stored in arrays; node 0 is the null sentinel.
    static int[] left, right, size, priority;
    static char[] ch;

    static int sz(int t) {
        return t == 0 ? 0 : size[t];
    }

    static int upd(int t) {
        if (t != 0) size[t] = 1 + sz(left[t]) + sz(right[t]);
        return t;
    }

    static int merge(int a, int b) {
        if (a == 0) return b;
        if (b == 0) return a;
        if (priority[a] < priority[b]) {
            right[a] = merge(right[a], b);
            return upd(a);
        } else {
            left[b] = merge(a, left[b]);
            return upd(b);
        }
    }

    // Split the first k nodes of t into the left part; returns both roots
    // packed into one long ((left << 32) | right).
    static long split(int t, int k) {
        if (t == 0) return 0L;
        if (sz(left[t]) >= k) {
            long res = split(left[t], k);
            left[t] = (int) res;
            int rightPart = upd(t);
            return ((long) (int) (res >> 32) << 32) | (rightPart & 0xffffffffL);
        } else {
            long res = split(right[t], k - sz(left[t]) - 1);
            right[t] = (int) (res >> 32);
            int leftPart = upd(t);
            return ((long) leftPart << 32) | (res & 0xffffffffL);
        }
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        String s = in.nextToken();

        int capacity = n + 1;
        left = new int[capacity];
        right = new int[capacity];
        size = new int[capacity];
        priority = new int[capacity];
        ch = new char[capacity];
        Random rng = new Random(1234567L);
        int root = 0;
        for (int i = 1; i <= n; i++) {
            ch[i] = s.charAt(i - 1);
            priority[i] = rng.nextInt();
            size[i] = 1;
            root = merge(root, i);
        }

        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            long p1 = split(root, a - 1);
            int prefix = (int) (p1 >> 32);
            int rest = (int) p1;
            long p2 = split(rest, b - a + 1);
            int cut = (int) (p2 >> 32);
            int suffix = (int) p2;
            root = merge(merge(prefix, suffix), cut);
        }

        StringBuilder sb = new StringBuilder(n);
        int[] stack = new int[n];
        int sp = 0;
        int cur = root;
        while (cur != 0 || sp > 0) {
            while (cur != 0) {
                stack[sp++] = cur;
                cur = left[cur];
            }
            cur = stack[--sp];
            sb.append(ch[cur]);
            cur = right[cur];
        }
        System.out.print(sb.append('\n'));
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        String nextToken() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && c <= ' ');
            if (c == -1) return "";
            StringBuilder sb = new StringBuilder();
            while (c != -1 && c > ' ') {
                sb.append((char) c);
                c = in.read();
            }
            return sb.toString();
        }

        int nextInt() throws IOException {
            return Integer.parseInt(nextToken());
        }
    }
}
