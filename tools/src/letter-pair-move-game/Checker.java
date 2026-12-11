import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Letter Pair Move Game. Exit 0 = accepted. Simulates every
 *  printed position: each step must move exactly one adjacent letter
 *  pair into the currently empty boxes (preserving order), the final
 *  letters must be sorted, moves <= 1000. A -1 verdict is cross-checked
 *  against the reference classification. */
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
        String start = in.next();
        if (start.length() != 2 * n) throw new Reject("bad input length");
        String first = out.peek();
        if ("-1".equals(first)) {
            out.nextLong();
            out.expectEnd();
            if (!ans.hasNext() || !"-1".equals(ans.peek())) {
                throw new Reject("claimed -1 but a solution exists");
            }
            return;
        }
        long k = out.nextLong();
        if (k < 0 || k > 1000) throw new Reject("move count " + k + " out of range");
        String cur = start;
        for (long step = 0; step < k; step++) {
            String nxt = out.next();
            if (!isLegalMove(cur, nxt)) {
                throw new Reject("illegal move at step " + (step + 1) + ": " + cur + " -> " + nxt);
            }
            cur = nxt;
        }
        out.expectEnd();
        String letters = cur.replace(".", "");
        String sorted = letters.chars().sorted().collect(StringBuilder::new, StringBuilder::appendCodePoint, StringBuilder::append).toString();
        if (!letters.equals(sorted)) throw new Reject("letters not sorted at the end");
    }

    static boolean isLegalMove(String cur, String nxt) {
        int len = cur.length();
        if (nxt.length() != len) return false;
        int dot = cur.indexOf('.');
        // nxt must place cur's letters from some adjacent pair (i,i+1),
        // neither a dot, into boxes dot,dot+1 (order preserved), and dots
        // move to i,i+1. Everything else unchanged.
        for (int i = 0; i + 1 < len; i++) {
            if (cur.charAt(i) == '.' || cur.charAt(i + 1) == '.') continue;
            if (i == dot || i == dot - 1) continue;  // pair would overlap/touch gap boxes wrongly; dots are at dot,dot+1
            StringBuilder sb = new StringBuilder(cur);
            sb.setCharAt(dot, cur.charAt(i));
            sb.setCharAt(dot + 1, cur.charAt(i + 1));
            sb.setCharAt(i, '.');
            sb.setCharAt(i + 1, '.');
            if (sb.toString().equals(nxt)) return true;
        }
        return false;
    }
}
