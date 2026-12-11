import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Planets and Kingdoms. Exit 0 = accepted. */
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
        long k = ans.nextLong(), got = out.nextLong();
        if (got != k) throw new Reject("there are " + k + " kingdoms, not " + got);
        // The reference labelling is correct; the contestant's must induce the same partition.
        int[] toAns = new int[(int) k + 1], toOut = new int[(int) k + 1];
        for (int v = 1; v <= n; v++) {
            int r = ans.nextInt();
            long c = out.nextLong();
            if (c < 1 || c > k) throw new Reject("label " + c + " of planet " + v + " is outside 1.." + k);
            int ci = (int) c;
            if (toAns[ci] == 0 && toOut[r] == 0) { toAns[ci] = r; toOut[r] = ci; }
            else if (toAns[ci] != r || toOut[r] != ci) throw new Reject("planet " + v + " is labelled inconsistently with its kingdom");
        }
        out.expectEnd();
    }
}
