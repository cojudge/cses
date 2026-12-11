import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Grid Coloring II. Exit 0 = accepted. */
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
        int m = in.nextInt();
        char[][] orig = new char[n][m];
        for (int i = 0; i < n; i++) {
            String row = in.next();
            if (row.length() != m) throw new Reject("test input row has wrong length");
            for (int j = 0; j < m; j++) orig[i][j] = row.charAt(j);
        }

        String first = out.next();
        if (first.equals("IMPOSSIBLE")) {
            String refFirst = ans.hasNext() ? ans.next() : "";
            if (!refFirst.equals("IMPOSSIBLE")) {
                throw new Reject("a valid coloring exists, but IMPOSSIBLE was printed");
            }
            out.expectEnd();
            return;
        }
        // Reference answer must not be IMPOSSIBLE.
        String refFirst = ans.hasNext() ? ans.next() : "";
        if (refFirst.equals("IMPOSSIBLE")) {
            throw new Reject("no valid coloring exists, but a grid was printed");
        }

        char[][] got = new char[n][m];
        String row0 = first;
        for (int i = 0; i < n; i++) {
            String row = (i == 0) ? row0 : out.next();
            if (row.length() != m) {
                throw new Reject("output row " + (i + 1) + " has length " + row.length() + ", expected " + m);
            }
            for (int j = 0; j < m; j++) got[i][j] = row.charAt(j);
        }
        out.expectEnd();

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                char c = got[i][j];
                if (c != 'A' && c != 'B' && c != 'C') {
                    throw new Reject("invalid character '" + c + "' at row " + (i + 1) + ", column " + (j + 1));
                }
                if (c == orig[i][j]) {
                    throw new Reject("cell (" + (i + 1) + "," + (j + 1) + ") kept its original character");
                }
                if (i + 1 < n && got[i + 1][j] == c) {
                    throw new Reject("adjacent equal characters in column " + (j + 1) + " at rows " + (i + 1) + "," + (i + 2));
                }
                if (j + 1 < m && got[i][j + 1] == c) {
                    throw new Reject("adjacent equal characters in row " + (i + 1) + " at columns " + (j + 1) + "," + (j + 2));
                }
            }
        }
    }
}
