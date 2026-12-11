import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Police Chase. Exit 0 = accepted. */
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
        int n = in.nextInt(), m = in.nextInt();
        HashMap<Long, Integer> id = new HashMap<>();
        int[] ea = new int[m], eb = new int[m];
        for (int i = 0; i < m; i++) {
            ea[i] = in.nextInt(); eb[i] = in.nextInt();
            id.put((long) Math.min(ea[i], eb[i]) * 1000 + Math.max(ea[i], eb[i]), i);
        }
        long best = ans.nextLong(), k = out.nextLong();
        if (k != best) throw new Reject("expected " + best + " streets, got " + k);
        boolean[] closed = new boolean[m];
        for (long i = 0; i < k; i++) {
            long a = out.nextLong(), b = out.nextLong();
            if (a < 1 || a > n || b < 1 || b > n) throw new Reject("crossing out of range");
            Integer e = id.get(Math.min(a, b) * 1000 + Math.max(a, b));
            if (e == null) throw new Reject("there is no street " + a + " " + b);
            if (closed[e]) throw new Reject("street " + a + " " + b + " listed twice");
            closed[e] = true;
        }
        out.expectEnd();
        ArrayList<Integer>[] adj = new ArrayList[n + 1];
        for (int v = 1; v <= n; v++) adj[v] = new ArrayList<>();
        for (int i = 0; i < m; i++) if (!closed[i]) { adj[ea[i]].add(eb[i]); adj[eb[i]].add(ea[i]); }
        boolean[] seen = new boolean[n + 1];
        ArrayDeque<Integer> st = new ArrayDeque<>();
        st.push(1); seen[1] = true;
        while (!st.isEmpty()) { int v = st.pop(); for (int u : adj[v]) if (!seen[u]) { seen[u] = true; st.push(u); } }
        if (seen[n]) throw new Reject("the harbour is still reachable from the bank");
    }
}
