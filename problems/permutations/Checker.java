import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Permutations. Exit 0 = accepted. */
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
        boolean possible = !ans.next().equals("NO");
        String first = out.next();
        if (first.equals("NO")) {
            if (!out.next().equals("SOLUTION")) throw new Reject("expected 'NO SOLUTION'");
            if (possible) throw new Reject("a beautiful permutation exists for n = " + n);
            out.expectEnd();
            return;
        }
        if (!possible) throw new Reject("no beautiful permutation exists for n = " + n + "; print NO SOLUTION");
        boolean[] seen = new boolean[n + 1];
        long prev = -1;
        for (int i = 0; i < n; i++) {
            long v = i == 0 ? parse(first) : out.nextLong();
            if (v < 1 || v > n) throw new Reject("value " + v + " is outside 1.." + n);
            if (seen[(int) v]) throw new Reject("value " + v + " appears twice");
            seen[(int) v] = true;
            if (prev != -1 && Math.abs(v - prev) == 1) throw new Reject("neighbours " + prev + " and " + v + " differ by 1");
            prev = v;
        }
        out.expectEnd();
    }
    static long parse(String s) {
        try { return Long.parseLong(s); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(s) + "'"); }
    }
}
