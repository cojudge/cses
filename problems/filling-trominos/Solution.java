import java.io.*;
import java.util.*;

/**
 * Reference solution: Filling Trominos (CSES 2423).
 *
 * A rectangle is tileable by L-trominoes iff its area is divisible by 3,
 * both sides are at least 2, and it is not a 3 by odd (or odd by 3) strip.
 * Tileable rectangles are decomposed into 2x3 / 3x2 blocks, apart from
 * the special 9x5, 9x7 and 9x9 blocks below (and their transposes);
 * other rectangles are split into smaller tileable sub-rectangles.
 */
public class Main {
    static int gn, gm;
    static List<int[]> trominoes;

    static final String[] TEMPLATE_9X5 = {
        "AABCC",
        "DABBC",
        "DDEFF",
        "GEEHF",
        "GGHHI",
        "JKKII",
        "JJKLL",
        "MNNOL",
        "MMNOO"
    };
    static final String[] TEMPLATE_9X7 = {
        "AABBCDD",
        "EAFBCCD",
        "EEFFGHH",
        "IIJGGKH",
        "LIJJKKM",
        "LLNOOMM",
        "PPNNOQQ",
        "RPSTTUQ",
        "RRSSTUU"
    };
    static final String[] TEMPLATE_9X9 = {
        "AABBCCDEE",
        "FAGBHCDDE",
        "FFGGHHIJJ",
        "KKLLMIINJ",
        "OKPLMMNNQ",
        "OOPPRSSQQ",
        "TTUURRSVV",
        "WTXUYZZaV",
        "WWXXYYZaa"
    };

    static boolean tileable(int n, int m) {
        if (n < 2 || m < 2) return false;
        if ((n * m) % 3 != 0) return false;
        if (n == 3 && m % 2 == 1) return false;
        if (m == 3 && n % 2 == 1) return false;
        return true;
    }

    static void addTromino(int r1, int c1, int r2, int c2, int r3, int c3) {
        trominoes.add(new int[] {r1 * gm + c1, r2 * gm + c2, r3 * gm + c3});
    }

    static void addBlock2x3(int r, int c) {
        addTromino(r, c, r, c + 1, r + 1, c);
        addTromino(r, c + 2, r + 1, c + 1, r + 1, c + 2);
    }

    static void addBlock3x2(int r, int c) {
        addTromino(r, c, r + 1, c, r, c + 1);
        addTromino(r + 1, c + 1, r + 2, c, r + 2, c + 1);
    }

    static void placeTemplate(String[] template, int top, int left, boolean transposed) {
        Map<Character, List<Integer>> groups = new LinkedHashMap<>();
        for (int r = 0; r < template.length; r++) {
            for (int c = 0; c < template[r].length(); c++) {
                int cellRow = transposed ? top + c : top + r;
                int cellCol = transposed ? left + r : left + c;
                groups.computeIfAbsent(template[r].charAt(c), k -> new ArrayList<>())
                        .add(cellRow * gm + cellCol);
            }
        }
        for (List<Integer> cells : groups.values()) {
            if (cells.size() != 3) throw new IllegalStateException("bad template");
            trominoes.add(new int[] {cells.get(0), cells.get(1), cells.get(2)});
        }
    }

    // Tile the sub-rectangle with top-left corner (r, c) and size h x w,
    // which must be one of the tileable shapes. Rectangles that are not
    // directly partitioned into 2x3 / 3x2 blocks (or one of the special
    // blocks below) are split along a full line into two smaller
    // tileable rectangles, which are tiled recursively.
    static void tile(int r, int c, int h, int w) {
        if (h % 2 == 0 && w % 3 == 0) {
            for (int rr = r; rr < r + h; rr += 2) {
                for (int cc = c; cc < c + w; cc += 3) addBlock2x3(rr, cc);
            }
            return;
        }
        if (w % 2 == 0 && h % 3 == 0) {
            for (int rr = r; rr < r + h; rr += 3) {
                for (int cc = c; cc < c + w; cc += 2) addBlock3x2(rr, cc);
            }
            return;
        }
        if (h == 9 && w == 5) { placeTemplate(TEMPLATE_9X5, r, c, false); return; }
        if (h == 9 && w == 7) { placeTemplate(TEMPLATE_9X7, r, c, false); return; }
        if (h == 9 && w == 9) { placeTemplate(TEMPLATE_9X9, r, c, false); return; }
        if (h == 5 && w == 9) { placeTemplate(TEMPLATE_9X5, r, c, true); return; }
        if (h == 7 && w == 9) { placeTemplate(TEMPLATE_9X7, r, c, true); return; }

        for (int ph = 1; ph < h; ph++) {
            if (tileable(ph, w) && tileable(h - ph, w)) {
                tile(r, c, ph, w);
                tile(r + ph, c, h - ph, w);
                return;
            }
        }
        for (int pw = 1; pw < w; pw++) {
            if (tileable(h, pw) && tileable(h, w - pw)) {
                tile(r, c, h, pw);
                tile(r, c + pw, h, w - pw);
                return;
            }
        }
        throw new IllegalStateException("unexpected shape " + h + "x" + w);
    }

    static String[] solveOne(int n, int m) {
        gn = n;
        gm = m;
        trominoes = new ArrayList<>();
        tile(0, 0, n, m);

        int[][] id = new int[n][m];
        for (int t = 0; t < trominoes.size(); t++) {
            for (int cell : trominoes.get(t)) id[cell / m][cell % m] = t;
        }

        // Greedily letter each tromino with a letter unused by its
        // already-lettered neighbours (at most 8 neighbours, 26 letters).
        char[] letterOf = new char[trominoes.size()];
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int t = 0; t < trominoes.size(); t++) {
            boolean[] used = new boolean[26];
            for (int cell : trominoes.get(t)) {
                int r = cell / m, c = cell % m;
                for (int[] d : dirs) {
                    int nr = r + d[0], nc = c + d[1];
                    if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
                    int nb = id[nr][nc];
                    if (nb != t && letterOf[nb] != 0) used[letterOf[nb] - 'A'] = true;
                }
            }
            for (int k = 0; k < 26; k++) {
                if (!used[k]) {
                    letterOf[t] = (char) ('A' + k);
                    break;
                }
            }
        }

        String[] rows = new String[n];
        for (int r = 0; r < n; r++) {
            StringBuilder sb = new StringBuilder(m);
            for (int c = 0; c < m; c++) sb.append(letterOf[id[r][c]]);
            rows[r] = sb.toString();
        }
        return rows;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int t = nextInt(in);
        StringBuilder out = new StringBuilder();
        for (int caseIdx = 0; caseIdx < t; caseIdx++) {
            int n = nextInt(in);
            int m = nextInt(in);
            if (!tileable(n, m)) {
                out.append("NO\n");
                continue;
            }
            out.append("YES\n");
            for (String row : solveOne(n, m)) out.append(row).append('\n');
        }
        System.out.print(out);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
