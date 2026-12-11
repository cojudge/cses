import java.io.*;
import java.util.*;

/** Reference solution: Reversals and Sums (CSES 2074). Implicit treap in arrays with a lazy reverse flag. */
public class Main {
    static int[] L, R, sz, pri;
    static long[] val, sum;
    static boolean[] rev;
    static Random rnd = new Random(12345);

    static void pull(int t) { sz[t] = 1 + sz[L[t]] + sz[R[t]]; sum[t] = val[t] + sum[L[t]] + sum[R[t]]; }

    static void push(int t) {
        if (t != 0 && rev[t]) {
            int tmp = L[t]; L[t] = R[t]; R[t] = tmp;
            if (L[t] != 0) rev[L[t]] ^= true;
            if (R[t] != 0) rev[R[t]] ^= true;
            rev[t] = false;
        }
    }

    static int splitL, splitR;

    // split t into the first k elements (splitL) and the rest (splitR); recursion depth is O(log n) expected
    static void split(int t, int k) {
        if (t == 0) { splitL = splitR = 0; return; }
        push(t);
        if (sz[L[t]] < k) {
            split(R[t], k - sz[L[t]] - 1);
            R[t] = splitL; pull(t); splitL = t;
        } else {
            split(L[t], k);
            L[t] = splitR; pull(t); splitR = t;
        }
    }

    static int merge(int a, int b) {
        if (a == 0) return b;
        if (b == 0) return a;
        if (pri[a] > pri[b]) { push(a); R[a] = merge(R[a], b); pull(a); return a; }
        push(b); L[b] = merge(a, L[b]); pull(b); return b;
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt();
        L = new int[n + 1]; R = new int[n + 1]; sz = new int[n + 1]; pri = new int[n + 1];
        val = new long[n + 1]; sum = new long[n + 1]; rev = new boolean[n + 1];
        // build a treap from the sorted sequence in O(n) with a stack (Cartesian tree on priorities)
        int[] stack = new int[n + 1];
        int top = 0;
        for (int i = 1; i <= n; i++) {
            val[i] = nextInt(); pri[i] = rnd.nextInt(); sz[i] = 1; sum[i] = val[i];
            int last = 0;
            while (top > 0 && pri[stack[top - 1]] < pri[i]) { last = stack[--top]; pull(last); }
            L[i] = last;
            if (top > 0) R[stack[top - 1]] = i;
            stack[top++] = i;
        }
        while (top > 0) pull(stack[--top]);
        int root = n >= 1 ? findRoot(n) : 0;
        StringBuilder sb = new StringBuilder();
        for (int q = 0; q < m; q++) {
            int t = nextInt(), a = nextInt(), b = nextInt();
            split(root, a - 1); int left = splitL, rest = splitR;
            split(rest, b - a + 1); int mid = splitL, right = splitR;
            if (t == 1) rev[mid] ^= true; else sb.append(sum[mid]).append('\n');
            root = merge(merge(left, mid), right);
        }
        System.out.print(sb);
    }

    static int findRoot(int n) { // the node with the highest priority is the root
        int best = 1;
        for (int i = 2; i <= n; i++) if (pri[i] > pri[best]) best = i;
        return best;
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
