import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Binary Subsequences. Exit 0 = accepted. Recomputes the
 *  number of distinct subsequences of the candidate string, checks it
 *  equals n, and checks its length equals the reference optimum. */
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
        long n = in.nextLong();
        String best = ans.next();
        String cand = out.next();
        out.expectEnd();
        if (cand.isEmpty()) throw new Reject("empty answer");
        for (int i = 0; i < cand.length(); i++) {
            char ch = cand.charAt(i);
            if (ch != '0' && ch != '1') throw new Reject("non-binary character '" + ch + "'");
        }
        if (cand.length() != best.length()) {
            throw new Reject("length " + cand.length() + " is not minimal (optimum is " + best.length() + ")");
        }
        long total = 1;
        long last0 = 0, last1 = 0;
        for (int i = 0; i < cand.length(); i++) {
            if (cand.charAt(i) == '0') {
                long nw = 2 * total - last0;
                last0 = total;
                total = nw;
            } else {
                long nw = 2 * total - last1;
                last1 = total;
                total = nw;
            }
            if (total > n + 1) {
                // Early stop: counts only grow, so this already exceeds.
                throw new Reject("too many distinct subsequences");
            }
        }
        if (total - 1 != n) {
            throw new Reject("distinct subsequence count is " + (total - 1) + ", expected " + n);
        }
    }
}
