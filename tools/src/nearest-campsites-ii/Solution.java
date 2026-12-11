import java.io.*;
import java.util.*;

/** Reference solution: Nearest Campsites II (CSES 3307). */
public class Main {
    static final class Point {
        int x, y, idx;
        Point(int x, int y, int idx) {
            this.x = x;
            this.y = y;
            this.idx = idx;
        }
    }

    static final class SegTree {
        int size;
        final int[] tree;
        static final int INF = Integer.MAX_VALUE / 2;

        SegTree(int n) {
            size = 1;
            while (size < n) size <<= 1;
            tree = new int[2 * size];
            Arrays.fill(tree, INF);
        }

        void pointUpdate(int pos, int value) {
            int p = pos + size;
            if (value >= tree[p]) return;
            tree[p] = value;
            for (p >>= 1; p >= 1; p >>= 1) {
                int nv = Math.min(tree[2 * p], tree[2 * p + 1]);
                if (tree[p] == nv) break;
                tree[p] = nv;
            }
        }

        int rangeMin(int l, int r) {
            if (l > r) return INF;
            l += size;
            r += size;
            int res = INF;
            while (l <= r) {
                if ((l & 1) == 1) res = Math.min(res, tree[l++]);
                if ((r & 1) == 0) res = Math.min(res, tree[r--]);
                l >>= 1;
                r >>= 1;
            }
            return res;
        }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int m = nextInt(in);
        List<Point> reserved = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            reserved.add(new Point(nextInt(in), nextInt(in), i));
        }
        List<Point> free = new ArrayList<>();
        for (int i = 0; i < m; i++) {
            free.add(new Point(nextInt(in), nextInt(in), i));
        }

        int[] ys = new int[n];
        for (int i = 0; i < n; i++) ys[i] = reserved.get(i).y;
        Arrays.sort(ys);
        int yn = 0;
        for (int i = 0; i < n; i++) {
            if (i == 0 || ys[i] != ys[i - 1]) ys[yn++] = ys[i];
        }
        int[] uniqYs = Arrays.copyOf(ys, yn);

        int[] answer = new int[m];
        Arrays.fill(answer, Integer.MAX_VALUE);

        // Four quadrant sweeps. For signs (sx, sy), reserved points in
        // the quadrant sx*(xp-xq) >= 0, sy*(yp-yq) >= 0 have Manhattan
        // distance (sx*xp + sy*yp) - (sx*xq + sy*yq); minimising the
        // distance there means minimising sx*xp + sy*yp.
        for (int sx : new int[] {1, -1}) {
            for (int sy : new int[] {1, -1}) {
                List<Point> resSorted = new ArrayList<>(reserved);
                List<Point> freeSorted = new ArrayList<>(free);
                Comparator<Point> byX = Comparator.comparingInt(p -> p.x);
                if (sx == 1) {
                    resSorted.sort(byX.reversed());
                    freeSorted.sort(byX.reversed());
                } else {
                    resSorted.sort(byX);
                    freeSorted.sort(byX);
                }
                SegTree seg = new SegTree(yn);
                int p = 0;
                for (Point q : freeSorted) {
                    while (p < resSorted.size()
                            && (sx == 1 ? resSorted.get(p).x >= q.x
                                        : resSorted.get(p).x <= q.x)) {
                        Point rp = resSorted.get(p++);
                        int yIdx = Arrays.binarySearch(uniqYs, rp.y);
                        seg.pointUpdate(yIdx, sx * rp.x + sy * rp.y);
                    }
                    int best;
                    if (sy == 1) {
                        int l = lowerBound(uniqYs, q.y);
                        best = seg.rangeMin(l, yn - 1);
                    } else {
                        int r = upperBound(uniqYs, q.y) - 1;
                        best = seg.rangeMin(0, r);
                    }
                    if (best < SegTree.INF) {
                        int dist = best - (sx * q.x + sy * q.y);
                        if (dist < answer[q.idx]) answer[q.idx] = dist;
                    }
                }
            }
        }

        StringBuilder out = new StringBuilder();
        for (int i = 0; i < m; i++) {
            if (i > 0) out.append(' ');
            out.append(answer[i]);
        }
        System.out.println(out);
    }

    static int lowerBound(int[] a, int val) {
        int lo = 0, hi = a.length;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (a[mid] < val) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }

    static int upperBound(int[] a, int val) {
        int lo = 0, hi = a.length;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (a[mid] <= val) lo = mid + 1;
            else hi = mid;
        }
        return lo;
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
