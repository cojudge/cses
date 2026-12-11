import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Coin Grid. Exit 0 = accepted. */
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
        boolean[][] coin = new boolean[n][n];
        for (int i = 0; i < n; i++) {
            String row = in.next();
            if (row.length() != n) throw new Reject("test input row has wrong length");
            for (int j = 0; j < n; j++) coin[i][j] = row.charAt(j) == 'o';
        }

        long expectedK = ans.nextLong(); // the reference number of moves is optimal
        long kLong = out.nextLong();
        if (kLong != expectedK) {
            throw new Reject("number of moves is " + kLong + " but the minimum is " + expectedK);
        }
        int k = (int) kLong;
        boolean[] rowChosen = new boolean[n];
        boolean[] colChosen = new boolean[n];
        for (int i = 0; i < k; i++) {
            int type = out.nextInt();
            int index = out.nextInt();
            if (type != 1 && type != 2) throw new Reject("move type must be 1 (row) or 2 (column), got " + type);
            if (index < 1 || index > n) throw new Reject("move index out of range: " + index);
            if (type == 1) {
                if (rowChosen[index - 1]) throw new Reject("repeated move for row " + index);
                rowChosen[index - 1] = true;
            } else {
                if (colChosen[index - 1]) throw new Reject("repeated move for column " + index);
                colChosen[index - 1] = true;
            }
        }
        out.expectEnd();

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (coin[i][j] && !rowChosen[i] && !colChosen[j]) {
                    throw new Reject("coin at row " + (i + 1) + ", column " + (j + 1) + " is not removed");
                }
            }
        }
    }
}
