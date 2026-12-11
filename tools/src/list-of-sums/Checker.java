import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: List of Sums. Exit 0 = accepted. */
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
        int m = n * (n - 1) / 2;
        long[] expected = new long[m];
        for (int i = 0; i < m; i++) expected[i] = in.nextLong();
        Arrays.sort(expected);

        long[] a = new long[n];
        for (int i = 0; i < n; i++) {
            a[i] = out.nextLong();
            if (a[i] < 1) throw new Reject("elements of A must be positive, got " + a[i]);
        }
        out.expectEnd();

        long[] generated = new long[m];
        int idx = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                generated[idx++] = a[i] + a[j];
            }
        }
        Arrays.sort(generated);
        if (!Arrays.equals(expected, generated)) {
            throw new Reject("pairwise sums of the output do not match the given list B");
        }
    }
}
