import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Task Assignment. Exit 0 = accepted. Validates that the
 *  assignment is a permutation whose summed cost equals both the claimed
 *  total and the reference optimum. */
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
        long[][] cost = new long[n + 1][n + 1];
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) cost[i][j] = in.nextLong();
        }

        long optimum = ans.nextLong();
        long claimed = out.nextLong();
        if (claimed != optimum) {
            throw new Reject("claimed cost " + claimed + " is not the optimum " + optimum);
        }
        boolean[] seenEmployee = new boolean[n + 1];
        boolean[] seenTask = new boolean[n + 1];
        long sum = 0;
        for (int i = 0; i < n; i++) {
            long a = out.nextLong(), b = out.nextLong();
            if (a < 1 || a > n || b < 1 || b > n) throw new Reject("assignment " + a + " " + b + " out of range");
            if (seenEmployee[(int) a]) throw new Reject("employee " + a + " assigned twice");
            if (seenTask[(int) b]) throw new Reject("task " + b + " assigned twice");
            seenEmployee[(int) a] = true;
            seenTask[(int) b] = true;
            sum += cost[(int) a][(int) b];
        }
        out.expectEnd();
        if (sum != claimed) {
            throw new Reject("assignment cost " + sum + " does not match claimed total " + claimed);
        }
    }
}
