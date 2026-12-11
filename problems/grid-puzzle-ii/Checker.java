import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Grid Puzzle II. Exit 0 = accepted. */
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
        for (int j = 0; j < n; j++) b[j] = in.nextInt();
        int[][] c = new int[n][n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) c[i][j] = in.nextInt();

        String first = out.next();
        String refFirst = ans.hasNext() ? ans.next() : "";
        if (first.equals("-1")) {
            if (!refFirst.equals("-1")) {
                throw new Reject("a valid choice exists, but -1 was printed");
            }
            out.expectEnd();
            return;
        }
        if (refFirst.equals("-1")) {
            throw new Reject("no valid choice exists, but a grid was printed");
        }
        long claimed;
        long optimal;
        try {
            claimed = Long.parseLong(first);
            optimal = Long.parseLong(refFirst);
        } catch (NumberFormatException e) {
            throw new Reject("first line must be -1 or the total number of coins");
        }
        if (claimed != optimal) {
            throw new Reject("printed total " + claimed + " is not the optimum " + optimal);
        }

        boolean[][] chosen = new boolean[n][n];
        long total = 0;
        for (int i = 0; i < n; i++) {
            String row = out.next();
            if (row.length() != n) {
                throw new Reject("output row " + (i + 1) + " has length " + row.length() + ", expected " + n);
            }
            for (int j = 0; j < n; j++) {
                char ch = row.charAt(j);
                if (ch != 'X' && ch != '.') {
                    throw new Reject("invalid character '" + ch + "' at row " + (i + 1) + ", column " + (j + 1));
                }
                chosen[i][j] = ch == 'X';
                if (chosen[i][j]) total += c[i][j];
            }
        }
        out.expectEnd();
        if (total != claimed) {
            throw new Reject("printed total " + claimed + " does not match the grid total " + total);
        }

        for (int i = 0; i < n; i++) {
            int cnt = 0;
            for (int j = 0; j < n; j++) if (chosen[i][j]) cnt++;
            if (cnt != a[i]) {
                throw new Reject("row " + (i + 1) + " has " + cnt + " chosen cells, expected " + a[i]);
            }
        }
        for (int j = 0; j < n; j++) {
            int cnt = 0;
            for (int i = 0; i < n; i++) if (chosen[i][j]) cnt++;
            if (cnt != b[j]) {
                throw new Reject("column " + (j + 1) + " has " + cnt + " chosen cells, expected " + b[j]);
            }
        }
    }
}
