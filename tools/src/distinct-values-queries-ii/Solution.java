import java.io.*;
import java.util.*;

/** Reference solution: Distinct Values Queries II (CSES 3356). prev[] in a max segment tree + TreeSet per value. */
public class Main {
    static int size;
    static int[] tree;

    static void setPrev(int i, int p) {
        int v = size + i;
        tree[v] = p;
        for (v >>= 1; v >= 1; v >>= 1) tree[v] = Math.max(tree[2 * v], tree[2 * v + 1]);
    }

    static int maxPrev(int l, int r) { // [l, r]
        int res = 0;
        for (l += size, r += size + 1; l < r; l >>= 1, r >>= 1) {
            if ((l & 1) == 1) res = Math.max(res, tree[l++]);
            if ((r & 1) == 1) res = Math.max(res, tree[--r]);
        }
        return res;
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        int[] x = new int[n + 1];
        size = 1;
        while (size < n + 1) size <<= 1;
        tree = new int[2 * size];
        HashMap<Integer, TreeSet<Integer>> pos = new HashMap<>();
        for (int i = 1; i <= n; i++) {
            x[i] = nextInt();
            TreeSet<Integer> s = pos.computeIfAbsent(x[i], z -> new TreeSet<>());
            setPrev(i, s.isEmpty() ? 0 : s.last());
            s.add(i);
        }
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int type = nextInt(), a = nextInt(), b = nextInt();
            if (type == 2) { sb.append(maxPrev(a, b) < a ? "YES\n" : "NO\n"); continue; }
            if (x[a] == b) continue;
            TreeSet<Integer> old = pos.get(x[a]);
            Integer lo = old.lower(a), hi = old.higher(a);
            old.remove(a);
            if (hi != null) setPrev(hi, lo == null ? 0 : lo);
            x[a] = b;
            TreeSet<Integer> s = pos.computeIfAbsent(b, z -> new TreeSet<>());
            lo = s.lower(a); hi = s.higher(a);
            s.add(a);
            setPrev(a, lo == null ? 0 : lo);
            if (hi != null) setPrev(hi, a);
        }
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = b == '-';
        if (neg) b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
}
