import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Round Trip. Exit 0 = accepted. */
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
        HashSet<Long> edges = new HashSet<>();
        for (int i = 0; i < m; i++) {
            long a = in.nextInt(), b = in.nextInt();
            edges.add(a * 200003L + b);
            edges.add(b * 200003L + a);
        }
        String expected = ans.next(), got = out.next();
        boolean expImp = expected.equals("IMPOSSIBLE"), gotImp = got.equals("IMPOSSIBLE");
        if (expImp || gotImp) {
            if (expImp != gotImp) throw new Reject(expImp ? "expected IMPOSSIBLE" : "a round trip exists");
            out.expectEnd();
            return;
        }
        long k;
        try { k = Long.parseLong(got); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(got) + "'"); }
        if (k < 4 || k > n + 1) throw new Reject("invalid number of cities " + k);
        long[] c = new long[(int) k];
        boolean[] used = new boolean[n + 1];
        for (int i = 0; i < k; i++) {
            c[i] = out.nextLong();
            if (c[i] < 1 || c[i] > n) throw new Reject("city " + c[i] + " out of range");
            if (i > 0 && !edges.contains(c[i - 1] * 200003L + c[i])) throw new Reject("no road between " + c[i - 1] + " and " + c[i]);
            if (i < k - 1) {
                if (used[(int) c[i]]) throw new Reject("city " + c[i] + " visited twice");
                used[(int) c[i]] = true;
            }
        }
        out.expectEnd();
        if (c[0] != c[(int) k - 1]) throw new Reject("trip does not return to its start");
    }
}
