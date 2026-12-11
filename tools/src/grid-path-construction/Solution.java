import java.io.*;
import java.util.*;

/**
 * Reference solution: Grid Path Construction (CSES 2418).
 * Existence: Itai-Papadimitriou-Szwarcfiter conditions (colour parity + forbidden 1-, 2-, 3-wide cases).
 * Construction: peel 2-wide strips free of endpoints and splice them in, else split into two rectangles,
 * else exhaustive search on small rectangles. Cells are encoded as y * 64 + x.
 */
public class Main {
    static int Y(int c) { return c >> 6; }
    static int X(int c) { return c & 63; }
    static int enc(int y, int x) { return (y << 6) | x; }

    static boolean forbiddenThree(int w, int sy, int sx, int ty, int tx) {
        for (int flip = 0; flip < 2; flip++) {
            int ax = flip == 1 ? w - 1 - sx : sx, bx = flip == 1 ? w - 1 - tx : tx;
            int oy, ox, ex;
            if (((sy + ax) & 1) == 1) { oy = sy; ox = ax; ex = bx; } else { oy = ty; ox = bx; ex = ax; }
            if (ox < ex - 1 || (oy == 1 && ox < ex)) return true;
        }
        return false;
    }

    /** Relative coordinates inside an h x w rectangle. */
    static boolean hasPath(int h, int w, int sy, int sx, int ty, int tx) {
        if (sy == ty && sx == tx) return h * w == 1;
        int cs = (sy + sx) & 1, ct = (ty + tx) & 1;
        if ((h * w) % 2 == 0) { if (cs == ct) return false; }
        else if (cs != 0 || ct != 0) return false;
        if (h == 1 || w == 1) {
            int len = Math.max(h, w), ps = Math.max(sy, sx), pt = Math.max(ty, tx);
            return Math.min(ps, pt) == 0 && Math.max(ps, pt) == len - 1;
        }
        if (h == 2 && sx == tx && sx > 0 && sx < w - 1) return false;
        if (w == 2 && sy == ty && sy > 0 && sy < h - 1) return false;
        if (h == 3 && w % 2 == 0 && forbiddenThree(w, sy, sx, ty, tx)) return false;
        if (w == 3 && h % 2 == 0 && forbiddenThree(h, sx, sy, tx, ty)) return false;
        return true;
    }

    static boolean has(int[] r, int c) { return Y(c) >= r[0] && Y(c) < r[0] + r[2] && X(c) >= r[1] && X(c) < r[1] + r[3]; }

    static boolean feasible(int[] r, int s, int t) {
        return hasPath(r[2], r[3], Y(s) - r[0], X(s) - r[1], Y(t) - r[0], X(t) - r[1]);
    }

    static final int[] DY = {-1, 1, 0, 0}, DX = {0, 0, -1, 1};

    static boolean dfs(int[] r, int cur, int t, boolean[] used, int[] path, int depth, int left) {
        if (left == 0) return cur == t;
        if (cur == t) return false;
        for (int d = 0; d < 4; d++) {
            int ny = Y(cur) + DY[d], nx = X(cur) + DX[d];
            if (ny < r[0] || ny >= r[0] + r[2] || nx < r[1] || nx >= r[1] + r[3]) continue;
            int id = (ny - r[0]) * r[3] + (nx - r[1]);
            if (used[id]) continue;
            used[id] = true;
            path[depth] = enc(ny, nx);
            boolean ok = true;
            int deadEnds = 0;
            for (int yy = r[0]; yy < r[0] + r[2] && ok; yy++)
                for (int xx = r[1]; xx < r[1] + r[3]; xx++) {
                    if (used[(yy - r[0]) * r[3] + (xx - r[1])]) continue;
                    int free = 0;
                    for (int e = 0; e < 4; e++) {
                        int zy = yy + DY[e], zx = xx + DX[e];
                        if (zy < r[0] || zy >= r[0] + r[2] || zx < r[1] || zx >= r[1] + r[3]) continue;
                        if ((zy == ny && zx == nx) || !used[(zy - r[0]) * r[3] + (zx - r[1])]) free++;
                    }
                    if (enc(yy, xx) == t) { if (free == 0) ok = false; }
                    else if (free == 0) ok = false;
                    else if (free == 1 && ++deadEnds > 1) ok = false;
                }
            if (ok && dfs(r, enc(ny, nx), t, used, path, depth + 1, left - 1)) return true;
            used[id] = false;
        }
        return false;
    }

    static int[] brute(int[] r, int s, int t) {
        boolean[] used = new boolean[r[2] * r[3]];
        used[(Y(s) - r[0]) * r[3] + (X(s) - r[1])] = true;
        int[] path = new int[r[2] * r[3]];
        path[0] = s;
        return dfs(r, s, t, used, path, 1, r[2] * r[3] - 1) ? path : null;
    }

    /** Inserts the 2-wide strip into the path at an edge along the boundary line. */
    static int[] splice(int[] p, int len, int[] inner, int[] outer, int[] linePos) {
        for (int i = 0; i + 1 < p.length; i++) {
            int a = linePos[i], b = linePos[i + 1];
            if (a < 0 || b < 0 || Math.abs(a - b) != 1) continue;
            int[] res = new int[p.length + 2 * len];
            int k = 0;
            for (int j = 0; j <= i; j++) res[k++] = p[j];
            if (b == a + 1) {
                for (int q = a; q >= 0; q--) res[k++] = inner[q];
                for (int q = 0; q < len; q++) res[k++] = outer[q];
                for (int q = len - 1; q >= b; q--) res[k++] = inner[q];
            } else {
                for (int q = a; q < len; q++) res[k++] = inner[q];
                for (int q = len - 1; q >= 0; q--) res[k++] = outer[q];
                for (int q = 0; q <= b; q++) res[k++] = inner[q];
            }
            for (int j = i + 1; j < p.length; j++) res[k++] = p[j];
            return res;
        }
        return null;
    }

    static int[] build(int[] r, int s, int t) {
        if (r[2] * r[3] == 1) return new int[]{s};
        int y0 = r[0], x0 = r[1], h = r[2], w = r[3];
        // peel two columns (left / right)
        if (h >= 3 && w >= 4) {
            for (int side = 0; side < 2; side++) {
                int sx = side == 0 ? x0 : x0 + w - 2;
                if (X(s) >= sx && X(s) <= sx + 1) continue;
                if (X(t) >= sx && X(t) <= sx + 1) continue;
                int[] rest = {y0, side == 0 ? x0 + 2 : x0, h, w - 2};
                if (!feasible(rest, s, t)) continue;
                int[] p = build(rest, s, t);
                if (p == null) continue;
                int lineX = side == 0 ? x0 + 2 : x0 + w - 3;
                int innerX = side == 0 ? x0 + 1 : x0 + w - 2, outerX = side == 0 ? x0 : x0 + w - 1;
                int[] inner = new int[h], outer = new int[h], pos = new int[p.length];
                for (int k = 0; k < h; k++) { inner[k] = enc(y0 + k, innerX); outer[k] = enc(y0 + k, outerX); }
                for (int i = 0; i < p.length; i++) pos[i] = X(p[i]) == lineX ? Y(p[i]) - y0 : -1;
                int[] res = splice(p, h, inner, outer, pos);
                if (res != null) return res;
            }
        }
        // peel two rows (top / bottom)
        if (w >= 3 && h >= 4) {
            for (int side = 0; side < 2; side++) {
                int sy = side == 0 ? y0 : y0 + h - 2;
                if (Y(s) >= sy && Y(s) <= sy + 1) continue;
                if (Y(t) >= sy && Y(t) <= sy + 1) continue;
                int[] rest = {side == 0 ? y0 + 2 : y0, x0, h - 2, w};
                if (!feasible(rest, s, t)) continue;
                int[] p = build(rest, s, t);
                if (p == null) continue;
                int lineY = side == 0 ? y0 + 2 : y0 + h - 3;
                int innerY = side == 0 ? y0 + 1 : y0 + h - 2, outerY = side == 0 ? y0 : y0 + h - 1;
                int[] inner = new int[w], outer = new int[w], pos = new int[p.length];
                for (int k = 0; k < w; k++) { inner[k] = enc(innerY, x0 + k); outer[k] = enc(outerY, x0 + k); }
                for (int i = 0; i < p.length; i++) pos[i] = Y(p[i]) == lineY ? X(p[i]) - x0 : -1;
                int[] res = splice(p, w, inner, outer, pos);
                if (res != null) return res;
            }
        }
        // split into two rectangles joined by one edge
        for (int vertical = 0; vertical < 2; vertical++) {
            int len = vertical == 1 ? w : h;
            for (int cut = 1; cut < len; cut++) {
                int[] A, B;
                if (vertical == 1) { A = new int[]{y0, x0, h, cut}; B = new int[]{y0, x0 + cut, h, w - cut}; }
                else { A = new int[]{y0, x0, cut, w}; B = new int[]{y0 + cut, x0, h - cut, w}; }
                int[] S = A, T = B;
                if (has(A, t) && has(B, s)) { S = B; T = A; }
                else if (!(has(A, s) && has(B, t))) continue;
                int along = vertical == 1 ? h : w;
                for (int k = 0; k < along; k++) {
                    int p, q;
                    if (vertical == 1) {
                        int xs = S[1] < T[1] ? S[1] + S[3] - 1 : S[1], xt = S[1] < T[1] ? T[1] : T[1] + T[3] - 1;
                        p = enc(y0 + k, xs); q = enc(y0 + k, xt);
                    } else {
                        int ys = S[0] < T[0] ? S[0] + S[2] - 1 : S[0], yt = S[0] < T[0] ? T[0] : T[0] + T[2] - 1;
                        p = enc(ys, x0 + k); q = enc(yt, x0 + k);
                    }
                    if (!feasible(S, s, p) || !feasible(T, q, t)) continue;
                    int[] a = build(S, s, p), b = build(T, q, t);
                    if (a == null || b == null) continue;
                    int[] res = Arrays.copyOf(a, a.length + b.length);
                    System.arraycopy(b, 0, res, a.length, b.length);
                    return res;
                }
            }
        }
        if (h * w <= 64) return brute(r, s, t);
        return null;
    }

    public static void main(String[] args) throws IOException {
        int tests = nextInt();
        StringBuilder sb = new StringBuilder();
        while (tests-- > 0) {
            int n = nextInt(), m = nextInt(), y1 = nextInt() - 1, x1 = nextInt() - 1, y2 = nextInt() - 1, x2 = nextInt() - 1;
            if (!hasPath(n, m, y1, x1, y2, x2)) { sb.append("NO\n"); continue; }
            int[] p = build(new int[]{0, 0, n, m}, enc(y1, x1), enc(y2, x2));
            sb.append("YES\n");
            for (int i = 0; i + 1 < p.length; i++) {
                int dy = Y(p[i + 1]) - Y(p[i]), dx = X(p[i + 1]) - X(p[i]);
                sb.append(dy == -1 ? 'U' : dy == 1 ? 'D' : dx == -1 ? 'L' : 'R');
            }
            sb.append('\n');
        }
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
