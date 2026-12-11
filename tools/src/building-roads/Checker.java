import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Building Roads. Exit 0 = accepted. */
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

    static int[] parent;

    static int find(int x) {
        while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
        return x;
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt(), m = in.nextInt();
        parent = new int[n + 1];
        for (int i = 0; i <= n; i++) parent[i] = i;
        for (int i = 0; i < m; i++) { int a = find(in.nextInt()), b = find(in.nextInt()); parent[a] = b; }
        long best = ans.nextLong();
        long k = out.nextLong();
        if (k != best) throw new Reject("expected " + best + " roads, got " + k);
        for (long i = 0; i < k; i++) {
            long a = out.nextLong(), b = out.nextLong();
            if (a < 1 || a > n || b < 1 || b > n) throw new Reject("city out of range in road " + (i + 1));
            if (a == b) throw new Reject("road " + (i + 1) + " connects a city to itself");
            parent[find((int) a)] = find((int) b);
        }
        out.expectEnd();
        for (int v = 2; v <= n; v++) if (find(v) != find(1)) throw new Reject("cities 1 and " + v + " are still disconnected");
    }
}
