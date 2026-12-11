import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Distinct Routes II. Exit 0 = accepted. */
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
        int n = in.nextInt(), m = in.nextInt(), k = in.nextInt();
        HashMap<Long, Integer> id = new HashMap<>();
        for (int i = 0; i < m; i++) id.put((long) in.nextInt() * 1000 + in.nextInt(), i);
        long best = ans.nextLong(), coins = out.nextLong();
        if (best == -1 || coins == -1) {
            if (best != coins) throw new Reject(best == -1 ? "it is impossible to play k days" : "k days can be played");
            out.expectEnd();
            return;
        }
        if (coins != best) throw new Reject("the minimum number of coins is " + best + ", not " + coins);
        boolean[] used = new boolean[m];
        long paid = 0;
        for (int d = 1; d <= k; d++) {
            long len = out.nextLong();
            if (len < 2 || len > m + 1) throw new Reject("invalid route length " + len + " on day " + d);
            long prev = out.nextLong();
            if (prev != 1) throw new Reject("route of day " + d + " does not start in room 1");
            for (long i = 1; i < len; i++) {
                long v = out.nextLong();
                if (v < 1 || v > n) throw new Reject("room " + v + " out of range");
                Integer e = id.get(prev * 1000 + v);
                if (e == null) throw new Reject("no teleporter from " + prev + " to " + v);
                if (used[e]) throw new Reject("teleporter " + prev + " -> " + v + " used twice");
                used[e] = true;
                paid++;
                prev = v;
            }
            if (prev != n) throw new Reject("route of day " + d + " does not end in room " + n);
        }
        out.expectEnd();
        if (paid != coins) throw new Reject("the routes use " + paid + " teleporters but " + coins + " coins were claimed");
    }
}
