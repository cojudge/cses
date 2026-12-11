import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Water Containers Moves. Exit 0 = accepted. */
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
        String nextTokenIfAny() {
            return hasNext() ? t[i++] : null;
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
        int a = in.nextInt();
        int b = in.nextInt();
        int x = in.nextInt();

        String first = ans.next(); // "-1" iff measuring is impossible
        boolean possible = !first.equals("-1");
        long optimal = possible ? ans.nextLong() : -1;

        String token = out.next();
        if (token.equals("-1")) {
            if (possible) throw new Reject("measuring is possible, but the output claims it is not");
            out.expectEnd();
            return;
        }
        if (!possible) throw new Reject("measuring is impossible, but a sequence was printed");
        long nLong;
        long mLong;
        try {
            nLong = Long.parseLong(token);
            mLong = out.nextLong();
        } catch (NumberFormatException e) {
            throw new Reject("first line must be '-1' or 'n m'");
        }
        if (nLong < 0 || nLong > Integer.MAX_VALUE) throw new Reject("invalid move count: " + nLong);
        if (mLong != optimal) {
            throw new Reject("total moved water is " + mLong + " but the optimum is " + optimal);
        }
        int n = (int) nLong;

        int ca = 0, cb = 0;
        long total = 0;
        for (int i = 0; i < n; i++) {
            String op = out.next();
            String arg = out.nextTokenIfAny();
            switch (op) {
                case "FILL": {
                    if (arg == null) throw new Reject("incomplete move at position " + (i + 1));
                    if (arg.equals("A")) {
                        if (ca == a) throw new Reject("move " + (i + 1) + ": FILL A on a full container moves no water");
                        total += a - ca;
                        ca = a;
                    } else if (arg.equals("B")) {
                        if (cb == b) throw new Reject("move " + (i + 1) + ": FILL B on a full container moves no water");
                        total += b - cb;
                        cb = b;
                    } else {
                        throw new Reject("move " + (i + 1) + ": FILL target must be A or B, got '" + arg + "'");
                    }
                    break;
                }
                case "EMPTY": {
                    if (arg == null) throw new Reject("incomplete move at position " + (i + 1));
                    if (arg.equals("A")) {
                        if (ca == 0) throw new Reject("move " + (i + 1) + ": EMPTY A on an empty container moves no water");
                        total += ca;
                        ca = 0;
                    } else if (arg.equals("B")) {
                        if (cb == 0) throw new Reject("move " + (i + 1) + ": EMPTY B on an empty container moves no water");
                        total += cb;
                        cb = 0;
                    } else {
                        throw new Reject("move " + (i + 1) + ": EMPTY target must be A or B, got '" + arg + "'");
                    }
                    break;
                }
                case "MOVE": {
                    String arg2 = out.nextTokenIfAny();
                    if (arg == null || arg2 == null) throw new Reject("incomplete move at position " + (i + 1));
                    if (arg.equals("A") && arg2.equals("B")) {
                        int pour = Math.min(ca, b - cb);
                        if (pour == 0) throw new Reject("move " + (i + 1) + ": MOVE A B moves no water");
                        total += pour;
                        ca -= pour;
                        cb += pour;
                    } else if (arg.equals("B") && arg2.equals("A")) {
                        int pour = Math.min(cb, a - ca);
                        if (pour == 0) throw new Reject("move " + (i + 1) + ": MOVE B A moves no water");
                        total += pour;
                        cb -= pour;
                        ca += pour;
                    } else {
                        throw new Reject("move " + (i + 1) + ": MOVE must be 'MOVE A B' or 'MOVE B A'");
                    }
                    break;
                }
                default:
                    throw new Reject("move " + (i + 1) + ": unknown move '" + abbrev(op) + "'");
            }
        }
        out.expectEnd();
        if (total != mLong) {
            throw new Reject("printed total " + mLong + " does not match the simulated total " + total);
        }
        if (ca != x) {
            throw new Reject("container A ends with " + ca + " units, expected " + x);
        }
    }
}
