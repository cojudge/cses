import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Longest Common Subsequence. Exit 0 = accepted. */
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

    static boolean isSubsequence(long[] sub, long[] arr) {
        int p = 0;
        for (long v : arr) if (p < sub.length && sub[p] == v) p++;
        return p == sub.length;
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt(), m = in.nextInt();
        long[] a = new long[n], b = new long[m];
        for (int i = 0; i < n; i++) a[i] = in.nextLong();
        for (int i = 0; i < m; i++) b[i] = in.nextLong();
        long expected = ans.nextLong();
        long k = out.nextLong();
        if (k != expected) throw new Reject("length should be " + expected + ", got " + k);
        long[] sub = new long[(int) k];
        for (int i = 0; i < k; i++) sub[i] = out.nextLong();
        out.expectEnd();
        if (!isSubsequence(sub, a)) throw new Reject("printed sequence is not a subsequence of the first array");
        if (!isSubsequence(sub, b)) throw new Reject("printed sequence is not a subsequence of the second array");
    }
}
