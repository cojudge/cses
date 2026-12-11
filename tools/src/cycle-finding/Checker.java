import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Cycle Finding. Exit 0 = accepted. */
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
        HashMap<Long, Long> best = new HashMap<>();  // cheapest edge for each ordered pair
        for (int i = 0; i < m; i++) {
            long a = in.nextInt(), b = in.nextInt(), c = in.nextLong();
            best.merge(a * 3000 + b, c, Math::min);
        }
        String expected = ans.next(), got = out.next();
        if (!got.equals("YES") && !got.equals("NO")) throw new Reject("expected YES or NO, got '" + abbrev(got) + "'");
        if (!got.equals(expected)) throw new Reject("answer should be " + expected);
        if (got.equals("NO")) { out.expectEnd(); return; }
        ArrayList<Long> cyc = new ArrayList<>();
        while (out.hasNext()) {
            long v = out.nextLong();
            if (v < 1 || v > n) throw new Reject("node " + v + " out of range");
            cyc.add(v);
            if (cyc.size() > n + 1) throw new Reject("cycle lists more than n + 1 nodes");
        }
        if (cyc.size() < 2) throw new Reject("cycle too short");
        if (!cyc.get(0).equals(cyc.get(cyc.size() - 1))) throw new Reject("cycle must start and end with the same node");
        boolean[] used = new boolean[n + 1];
        long total = 0;
        for (int i = 0; i + 1 < cyc.size(); i++) {
            long a = cyc.get(i), b = cyc.get(i + 1);
            if (used[(int) a]) throw new Reject("node " + a + " repeats inside the cycle");
            used[(int) a] = true;
            Long w = best.get(a * 3000 + b);
            if (w == null) throw new Reject("no edge from " + a + " to " + b);
            total += w;
        }
        if (total >= 0) throw new Reject("cycle weight " + total + " is not negative");
    }
}
