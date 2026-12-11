import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: School Dance. Exit 0 = accepted. */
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
        int n = in.nextInt(), m = in.nextInt(), k = in.nextInt();
        HashSet<Long> ok = new HashSet<>();
        for (int i = 0; i < k; i++) ok.add((long) in.nextInt() * 1000 + in.nextInt());
        long best = ans.nextLong(), r = out.nextLong();
        if (r != best) throw new Reject("expected " + best + " pairs, got " + r);
        boolean[] boy = new boolean[n + 1], girl = new boolean[m + 1];
        for (long i = 0; i < r; i++) {
            long a = out.nextLong(), b = out.nextLong();
            if (a < 1 || a > n || b < 1 || b > m) throw new Reject("pupil out of range in pair " + (i + 1));
            if (!ok.contains(a * 1000 + b)) throw new Reject("boy " + a + " and girl " + b + " are not a possible pair");
            if (boy[(int) a]) throw new Reject("boy " + a + " dances twice");
            if (girl[(int) b]) throw new Reject("girl " + b + " dances twice");
            boy[(int) a] = true; girl[(int) b] = true;
        }
        out.expectEnd();
    }
}
