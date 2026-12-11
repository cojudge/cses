import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: New Flight Routes. Exit 0 = accepted. Validates that the
 *  number of added flights equals the optimum max(sources, sinks) of
 *  the input's SCC condensation and that the augmented graph is
 *  strongly connected. */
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
        List<Integer>[] adj = new ArrayList[n + 1];
        List<Integer>[] radj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) {
            adj[i] = new ArrayList<>();
            radj[i] = new ArrayList<>();
        }
        int[] eu = new int[m];
        int[] ev = new int[m];
        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            if (a < 1 || a > n || b < 1 || b > n) throw new Reject("bad edge in input");
            eu[i] = a;
            ev[i] = b;
            adj[a].add(b);
            radj[b].add(a);
        }

        // SCCs of the input graph (iterative Kosaraju).
        boolean[] used = new boolean[n + 1];
        int[] iterIdx = new int[n + 1];
        int[] order = new int[n];
        int ordCnt = 0;
        int[] stack = new int[Math.max(n, 1)];
        for (int s = 1; s <= n; s++) {
            if (used[s]) continue;
            int sp = 0;
            used[s] = true;
            stack[sp++] = s;
            while (sp > 0) {
                int u = stack[sp - 1];
                if (iterIdx[u] < adj[u].size()) {
                    int v = adj[u].get(iterIdx[u]++);
                    if (!used[v]) {
                        used[v] = true;
                        stack[sp++] = v;
                    }
                } else {
                    sp--;
                    order[ordCnt++] = u;
                }
            }
        }
        int[] comp = new int[n + 1];
        Arrays.fill(comp, -1);
        int compCnt = 0;
        int[] stack2 = new int[Math.max(n, 1)];
        for (int i = n - 1; i >= 0; i--) {
            int s = order[i];
            if (comp[s] != -1) continue;
            int sp = 0;
            comp[s] = compCnt;
            stack2[sp++] = s;
            while (sp > 0) {
                int u = stack2[--sp];
                for (int v : radj[u]) {
                    if (comp[v] == -1) {
                        comp[v] = compCnt;
                        stack2[sp++] = v;
                    }
                }
            }
            compCnt++;
        }
        long[] packed = new long[m];
        int packedCnt = 0;
        for (int i = 0; i < m; i++) {
            int ca = comp[eu[i]], cb = comp[ev[i]];
            if (ca != cb) packed[packedCnt++] = ((long) ca << 32) | (cb & 0xffffffffL);
        }
        Arrays.sort(packed, 0, packedCnt);
        int[] indeg = new int[compCnt];
        int[] outdeg = new int[compCnt];
        long prevKey = -1;
        boolean first = true;
        for (int i = 0; i < packedCnt; i++) {
            if (!first && packed[i] == prevKey) continue;
            first = false;
            prevKey = packed[i];
            int ca = (int) (packed[i] >> 32);
            int cb = (int) packed[i];
            outdeg[ca]++;
            indeg[cb]++;
        }
        int sources = 0, sinks = 0;
        for (int c = 0; c < compCnt; c++) {
            if (indeg[c] == 0) sources++;
            if (outdeg[c] == 0) sinks++;
        }
        long expectedK = compCnt == 1 ? 0 : Math.max(sources, sinks);

        long k = out.nextLong();
        if (k != expectedK) {
            throw new Reject("expected the minimum " + expectedK + " new flights, got " + k);
        }
        for (long i = 0; i < k; i++) {
            long a = out.nextLong(), b = out.nextLong();
            if (a < 1 || a > n || b < 1 || b > n || a == b) throw new Reject("bad new flight " + a + " " + b);
            adj[(int) a].add((int) b);
            radj[(int) b].add((int) a);
        }
        out.expectEnd();

        if (countReachable(adj, n) != n || countReachable(radj, n) != n) {
            throw new Reject("augmented graph is not strongly connected");
        }
    }

    static int countReachable(List<Integer>[] adj, int n) {
        boolean[] seen = new boolean[n + 1];
        int[] stack = new int[Math.max(n, 1)];
        int sp = 0;
        int cnt = 0;
        seen[1] = true;
        stack[sp++] = 1;
        while (sp > 0) {
            int u = stack[--sp];
            cnt++;
            for (int v : adj[u]) {
                if (!seen[v]) {
                    seen[v] = true;
                    stack[sp++] = v;
                }
            }
        }
        return cnt;
    }
}
