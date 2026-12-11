import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Inverse Suffix Array. Exit 0 = accepted. */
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
        int[] sa = new int[n];
        for (int i = 0; i < n; i++) sa[i] = in.nextInt() - 1;
        String expected = ans.next(), got = out.next();
        out.expectEnd();
        if (expected.equals("-1") || got.equals("-1")) {
            if (!got.equals(expected)) throw new Reject(expected.equals("-1") ? "no string has this suffix array" : "a valid string exists");
            return;
        }
        if (got.length() != n) throw new Reject("string has length " + got.length() + ", expected " + n);
        for (int i = 0; i < n; i++) if (got.charAt(i) < 'a' || got.charAt(i) > 'z') throw new Reject("invalid character '" + got.charAt(i) + "'");
        // compute the suffix array of the output by prefix doubling and compare
        int[] rank = new int[n], tmp = new int[n];
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) { idx[i] = i; rank[i] = got.charAt(i); }
        for (int k = 1; ; k <<= 1) {
            final int kk = k;
            final int[] r = rank;
            Comparator<Integer> cmp = (a, b) -> {
                if (r[a] != r[b]) return Integer.compare(r[a], r[b]);
                int ra = a + kk < n ? r[a + kk] : -1, rb = b + kk < n ? r[b + kk] : -1;
                return Integer.compare(ra, rb);
            };
            Arrays.sort(idx, cmp);
            tmp[idx[0]] = 0;
            for (int i = 1; i < n; i++) tmp[idx[i]] = tmp[idx[i - 1]] + (cmp.compare(idx[i - 1], idx[i]) < 0 ? 1 : 0);
            rank = tmp.clone();
            if (rank[idx[n - 1]] == n - 1 || k >= n) break;
        }
        for (int i = 0; i < n; i++) if (idx[i] != sa[i]) throw new Reject("the suffix array of the output differs at position " + (i + 1));
    }
}
