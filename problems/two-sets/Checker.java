import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Two Sets. Exit 0 = accepted. */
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
        String expected = ans.next(), got = out.next();
        if (!got.equals("YES") && !got.equals("NO")) throw new Reject("expected YES or NO, got '" + abbrev(got) + "'");
        if (!got.equals(expected)) throw new Reject("answer should be " + expected);
        if (got.equals("NO")) { out.expectEnd(); return; }
        int[] owner = new int[n + 1];
        long[] sum = new long[3];
        int total = 0;
        for (int set = 1; set <= 2; set++) {
            long size = out.nextLong();
            if (size < 0 || size > n) throw new Reject("invalid size " + size + " for set " + set);
            for (long i = 0; i < size; i++) {
                long v = out.nextLong();
                if (v < 1 || v > n) throw new Reject("value " + v + " is outside 1.." + n);
                if (owner[(int) v] != 0) throw new Reject("value " + v + " is used more than once");
                owner[(int) v] = set;
                sum[set] += v;
                total++;
            }
        }
        out.expectEnd();
        if (total != n) throw new Reject("only " + total + " of the " + n + " numbers are used");
        if (sum[1] != sum[2]) throw new Reject("sums differ: " + sum[1] + " vs " + sum[2]);
    }
}
