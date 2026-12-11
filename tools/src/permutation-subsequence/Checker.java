import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Permutation Subsequence. Exit 0 = accepted. */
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

    static boolean isSubsequence(int[] arr, int[] sub) {
        int p = 0;
        for (int v : arr) {
            if (p < sub.length && v == sub[p]) p++;
        }
        return p == sub.length;
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt();
        int m = in.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = in.nextInt();
        int[] b = new int[m];
        for (int i = 0; i < m; i++) b[i] = in.nextInt();

        long expectedLen = ans.nextLong(); // length of a reference answer is optimal

        long lenLong = out.nextLong();
        if (lenLong < 0 || lenLong > Integer.MAX_VALUE) {
            throw new Reject("invalid subsequence length: " + lenLong);
        }
        if (lenLong != expectedLen) {
            throw new Reject("printed length " + lenLong + " is not the optimum " + expectedLen);
        }
        int len = (int) lenLong;
        int[] sub = new int[len];
        for (int i = 0; i < len; i++) sub[i] = out.nextInt();
        out.expectEnd();

        if (!isSubsequence(a, sub)) throw new Reject("the printed sequence is not a subsequence of the first array");
        if (!isSubsequence(b, sub)) throw new Reject("the printed sequence is not a subsequence of the second array");
    }
}
