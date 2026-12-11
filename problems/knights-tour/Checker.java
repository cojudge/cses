import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Knight's Tour. Exit 0 = accepted. */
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
        int x = in.nextInt(), y = in.nextInt();
        int[] rowOf = new int[65], colOf = new int[65];
        boolean[] seen = new boolean[65];
        for (int r = 0; r < 8; r++)
            for (int c = 0; c < 8; c++) {
                long v = out.nextLong();
                if (v < 1 || v > 64) throw new Reject("number " + v + " outside 1..64");
                if (seen[(int) v]) throw new Reject("number " + v + " appears twice");
                seen[(int) v] = true;
                rowOf[(int) v] = r; colOf[(int) v] = c;
            }
        out.expectEnd();
        if (rowOf[1] != y - 1 || colOf[1] != x - 1) throw new Reject("the tour does not start at column " + x + ", row " + y);
        for (int k = 1; k < 64; k++) {
            int dr = Math.abs(rowOf[k + 1] - rowOf[k]), dc = Math.abs(colOf[k + 1] - colOf[k]);
            if (!((dr == 1 && dc == 2) || (dr == 2 && dc == 1))) throw new Reject("move " + k + " -> " + (k + 1) + " is not a knight move");
        }
    }
}
