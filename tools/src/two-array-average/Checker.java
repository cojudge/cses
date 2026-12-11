import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Two Array Average. Exit 0 = accepted. Computes the average
 *  achieved by the candidate prefix sizes and compares it against the
 *  reference optimum within abs/rel 1e-6. */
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
        long[] pa = new long[n + 1];
        long[] pb = new long[n + 1];
        for (int i = 1; i <= n; i++) pa[i] = pa[i - 1] + in.nextLong();
        for (int i = 1; i <= n; i++) pb[i] = pb[i - 1] + in.nextLong();

        long bestI = ans.nextLong();
        long bestJ = ans.nextLong();
        if (bestI < 1 || bestI > n || bestJ < 1 || bestJ > n) throw new Reject("reference answer out of range");
        double optAvg = (double) (pa[(int) bestI] + pb[(int) bestJ]) / (bestI + bestJ);

        long i = out.nextLong();
        long j = out.nextLong();
        out.expectEnd();
        if (i < 1 || i > n || j < 1 || j > n) throw new Reject("prefix sizes out of range");
        double avg = (double) (pa[(int) i] + pb[(int) j]) / (i + j);
        double diff = Math.abs(avg - optAvg);
        if (diff > 1e-6 && diff > 1e-6 * Math.abs(optAvg)) {
            throw new Reject("average " + avg + " differs from optimum " + optAvg + " by more than 1e-6");
        }
    }
}
