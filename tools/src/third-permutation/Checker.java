import java.io.*;
import java.nio.file.*;

/** Checker: Third Permutation. Exit 0 = accepted. */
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
        int[] a = new int[n];
        int[] b = new int[n];
        for (int i = 0; i < n; i++) a[i] = in.nextInt();
        for (int i = 0; i < n; i++) b[i] = in.nextInt();

        String first = out.next();
        if (first.equals("IMPOSSIBLE")) {
            // For n >= 3 a suitable permutation always exists (and for
            // n = 2 every position forbids both values 1 and 2, since
            // a[i] != b[i]), so IMPOSSIBLE is correct exactly for n = 2.
            if (n != 2) throw new Reject("IMPOSSIBLE claimed, but a solution always exists for n >= 3");
            out.expectEnd();
            return;
        }
        boolean[] seen = new boolean[n + 1];
        for (int i = 0; i < n; i++) {
            long cv;
            if (i == 0) {
                try { cv = Long.parseLong(first); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(first) + "'"); }
            } else {
                cv = out.nextLong();
            }
            if (cv < 1 || cv > n) throw new Reject("value out of range 1.." + n + ": " + cv);
            if (seen[(int) cv]) throw new Reject("value repeated: " + cv);
            seen[(int) cv] = true;
            if (cv == a[i]) throw new Reject("c[" + (i + 1) + "] equals a[" + (i + 1) + "]");
            if (cv == b[i]) throw new Reject("c[" + (i + 1) + "] equals b[" + (i + 1) + "]");
        }
        out.expectEnd();
    }
}
