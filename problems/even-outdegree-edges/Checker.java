import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Even Outdegree Edges. Exit 0 = accepted. Validates that
 *  every input edge is oriented exactly once and every outdegree is
 *  even, or that IMPOSSIBLE matches the component edge parity. */
public class Main {
    static final class Tokens {
        private final String[] t;
        private int i = 0;
        Tokens(String file) throws IOException {
            String s = new String(Files.readAllBytes(Paths.get(file)));
            String trimmed = s.trim();
            t = trimmed.isEmpty() ? new String[0] : trimmed.split("\\s+");
        }
        boolean hasNext() { return i < t.length; }
        String peek() { return hasNext() ? t[i] : null; }
        String next() {
            if (i >= t.length) throw new Reject("output ended too early");
            return t[i++];
        }
        long nextLong() {
            String s = next();
            try { return Long.parseLong(s); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(s) + "'"); }
        }
        int nextInt() { return (int) nextLong(); }
        void expectEnd() { if (hasNext()) throw new Reject("extra output after the answer: '" + abbrev(t[i]) + "'"); }
    }

    static final class Reject extends RuntimeException {
        Reject(String m) { super(m); }
    }

    static String abbrev(String s) { return s.length() > 40 ? s.substring(0, 40) + "..." : s; }

    static long pack(long a, long b) {
        long lo = Math.min(a, b), hi = Math.max(a, b);
        return (lo << 32) | (hi & 0xffffffffL);
    }

    static int find(int[] parent, int x) {
        int root = x;
        while (parent[root] != root) root = parent[root];
        while (parent[x] != x) {
            int nxt = parent[x];
            parent[x] = root;
            x = nxt;
        }
        return root;
    }

    public static void main(String[] args) throws IOException {
        Tokens in = new Tokens("input.txt"), out = new Tokens("output.txt"), ans = new Tokens("answer.txt");
        try {
            check(in, out, ans);
        } catch (Reject r) {
            System.out.println("Wrong answer: " + r.getMessage());
            System.exit(1);
        }
        System.out.println("ok");
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt();
        int m = in.nextInt();
        Map<Long, Integer> remaining = new HashMap<>();
        int[] eu = new int[m];
        int[] ev = new int[m];
        int[] parent = new int[n + 1];
        int[] size = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            parent[i] = i;
            size[i] = 1;
        }
        for (int i = 0; i < m; i++) {
            long a = in.nextLong(), b = in.nextLong();
            if (a < 1 || a > n || b < 1 || b > n || a == b) throw new Reject("bad edge in input");
            eu[i] = (int) a;
            ev[i] = (int) b;
            remaining.merge(pack(a, b), 1, Integer::sum);
            int ra = find(parent, (int) a);
            int rb = find(parent, (int) b);
            if (ra != rb) {
                if (size[ra] < size[rb]) {
                    int t = ra;
                    ra = rb;
                    rb = t;
                }
                parent[rb] = ra;
                size[ra] += size[rb];
            }
        }
        int[] edgeCount = new int[n + 1];
        for (int i = 0; i < m; i++) edgeCount[find(parent, eu[i])]++;
        boolean impossibleExpected = false;
        for (int i = 1; i <= n; i++) {
            if (edgeCount[i] % 2 != 0) impossibleExpected = true;
        }

        if (out.hasNext() && "IMPOSSIBLE".equals(out.peek())) {
            out.next();
            out.expectEnd();
            if (!impossibleExpected) {
                throw new Reject("claimed IMPOSSIBLE but every component has an even number of edges");
            }
            return;
        }

        boolean[] outParity = new boolean[n + 1];
        for (int i = 0; i < m; i++) {
            long a = out.nextLong(), b = out.nextLong();
            if (a < 1 || a > n || b < 1 || b > n || a == b) throw new Reject("bad directed edge " + a + " " + b);
            long key = pack(a, b);
            Integer count = remaining.get(key);
            if (count == null) throw new Reject("edge " + a + " " + b + " is not an unused input edge");
            if (count == 1) remaining.remove(key);
            else remaining.put(key, count - 1);
            outParity[(int) a] = !outParity[(int) a];
        }
        out.expectEnd();
        if (!remaining.isEmpty()) throw new Reject("some input edges were not oriented");
        for (int i = 1; i <= n; i++) {
            if (outParity[i]) throw new Reject("node " + i + " has odd outdegree");
        }
        if (impossibleExpected) throw new Reject("orientation claimed but a component has an odd number of edges");
    }
}
