import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Grid Coloring I. Exit 0 = accepted. */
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
        int n = in.nextInt(), m = in.nextInt();
        String[] orig = new String[n];
        for (int i = 0; i < n; i++) orig[i] = in.next();
        String first = out.next();
        if (first.equals("IMPOSSIBLE")) throw new Reject("a valid colouring always exists here");
        String[] g = new String[n];
        for (int i = 0; i < n; i++) {
            g[i] = i == 0 ? first : out.next();
            if (g[i].length() != m) throw new Reject("row " + (i + 1) + " has length " + g[i].length() + ", expected " + m);
        }
        out.expectEnd();
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                char ch = g[i].charAt(j);
                if (ch < 'A' || ch > 'D') throw new Reject("invalid letter '" + ch + "' at row " + (i + 1) + ", column " + (j + 1));
                if (ch == orig[i].charAt(j)) throw new Reject("cell at row " + (i + 1) + ", column " + (j + 1) + " keeps its letter " + ch);
                if (i > 0 && g[i - 1].charAt(j) == ch) throw new Reject("cells at rows " + i + "-" + (i + 1) + ", column " + (j + 1) + " share letter " + ch);
                if (j > 0 && g[i].charAt(j - 1) == ch) throw new Reject("cells at row " + (i + 1) + ", columns " + j + "-" + (j + 1) + " share letter " + ch);
            }
        }
    }
}
