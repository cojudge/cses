import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Strongly Connected Edges. Exit 0 = accepted. Validates that
 *  every input edge is oriented exactly once and the result is strongly
 *  connected, or that IMPOSSIBLE matches the reference classification. */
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
        for (int i = 0; i < m; i++) {
            long a = in.nextLong(), b = in.nextLong();
            if (a < 1 || a > n || b < 1 || b > n || a == b) throw new Reject("bad edge in input");
            remaining.merge(pack(a, b), 1, Integer::sum);
        }

        if (out.hasNext() && "IMPOSSIBLE".equals(out.peek())) {
            out.next();
            out.expectEnd();
            if (!ans.hasNext() || !"IMPOSSIBLE".equals(ans.next())) {
                throw new Reject("claimed IMPOSSIBLE but a strongly connected orientation exists");
            }
            return;
        }

        List<Integer>[] adj = new ArrayList[n + 1];
        List<Integer>[] radj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) {
            adj[i] = new ArrayList<>();
            radj[i] = new ArrayList<>();
        }
        for (int i = 0; i < m; i++) {
            long a = out.nextLong(), b = out.nextLong();
            if (a < 1 || a > n || b < 1 || b > n || a == b) throw new Reject("bad directed edge " + a + " " + b);
            long key = pack(a, b);
            Integer count = remaining.get(key);
            if (count == null) throw new Reject("edge " + a + " " + b + " is not an unused input edge");
            if (count == 1) remaining.remove(key);
            else remaining.put(key, count - 1);
            adj[(int) a].add((int) b);
            radj[(int) b].add((int) a);
        }
        out.expectEnd();
        if (!remaining.isEmpty()) throw new Reject("some input edges were not oriented");

        if (countReachable(adj, n) != n || countReachable(radj, n) != n) {
            throw new Reject("directed graph is not strongly connected");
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
