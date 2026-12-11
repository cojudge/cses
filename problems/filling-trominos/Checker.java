import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Filling Trominos. Exit 0 = accepted. */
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

    // A rectangle is tileable by L-trominoes iff its area is divisible
    // by 3, both sides are at least 2, and it is not 3 by odd or odd by 3.
    static boolean tileable(int n, int m) {
        if (n < 2 || m < 2) return false;
        if ((n * m) % 3 != 0) return false;
        if (n == 3 && m % 2 == 1) return false;
        if (m == 3 && n % 2 == 1) return false;
        return true;
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int t = in.nextInt();
        for (int caseIdx = 0; caseIdx < t; caseIdx++) {
            int n = in.nextInt();
            int m = in.nextInt();
            String verdict = out.next();
            if (verdict.equals("NO")) {
                if (tileable(n, m)) throw new Reject("case " + n + "x" + m + ": NO claimed, but a tiling exists");
                continue;
            }
            if (!verdict.equals("YES")) throw new Reject("expected YES or NO, got '" + abbrev(verdict) + "'");

            char[][] grid = new char[n][m];
            for (int r = 0; r < n; r++) {
                String row = out.next();
                if (row.length() != m) throw new Reject("row " + r + " has length " + row.length() + ", expected " + m);
                for (int c = 0; c < m; c++) {
                    char ch = row.charAt(c);
                    if (ch < 'A' || ch > 'Z') throw new Reject("character outside A-Z in row " + r + ": '" + ch + "'");
                    grid[r][c] = ch;
                }
            }

            // Connected components of equal letters (4-neighbourhood)
            // must be exactly the trominoes: 3 cells in a 2x2 square.
            boolean[][] seen = new boolean[n][m];
            int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
            ArrayDeque<int[]> stack = new ArrayDeque<>();
            for (int sr = 0; sr < n; sr++) {
                for (int sc = 0; sc < m; sc++) {
                    if (seen[sr][sc]) continue;
                    char letter = grid[sr][sc];
                    int size = 0;
                    int minR = sr, maxR = sr, minC = sc, maxC = sc;
                    stack.clear();
                    stack.push(new int[] {sr, sc});
                    seen[sr][sc] = true;
                    while (!stack.isEmpty()) {
                        int[] cell = stack.pop();
                        size++;
                        minR = Math.min(minR, cell[0]);
                        maxR = Math.max(maxR, cell[0]);
                        minC = Math.min(minC, cell[1]);
                        maxC = Math.max(maxC, cell[1]);
                        for (int[] d : dirs) {
                            int nr = cell[0] + d[0], nc = cell[1] + d[1];
                            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
                            if (seen[nr][nc] || grid[nr][nc] != letter) continue;
                            seen[nr][nc] = true;
                            stack.push(new int[] {nr, nc});
                        }
                    }
                    if (size != 3) throw new Reject("component of '" + letter + "' at (" + sr + "," + sc + ") has size " + size + ", expected 3");
                    if (maxR - minR + 1 != 2 || maxC - minC + 1 != 2) throw new Reject("component of '" + letter + "' at (" + sr + "," + sc + ") is not an L-tromino");
                }
            }
        }
        out.expectEnd();
    }
}
