import java.io.*;
import java.util.Arrays;

/** Reference solution: Salary Queries (CSES 1144). Compression + Fenwick tree over salaries. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int q = in.nextInt();
        int[] salary = new int[n + 1];
        for (int i = 1; i <= n; i++) salary[i] = in.nextInt();

        char[] type = new char[q];
        int[] arg1 = new int[q];
        int[] arg2 = new int[q];
        int[] coords = new int[n + q];
        System.arraycopy(salary, 1, coords, 0, n);
        int coordCount = n;
        for (int i = 0; i < q; i++) {
            type[i] = in.nextNonWhitespace();
            arg1[i] = in.nextInt();
            arg2[i] = in.nextInt();
            if (type[i] == '!') coords[coordCount++] = arg2[i];
        }
        Arrays.sort(coords, 0, coordCount);
        int m = 0;
        for (int i = 0; i < coordCount; i++) {
            if (i == 0 || coords[i] != coords[i - 1]) coords[m++] = coords[i];
        }
        int[] uniq = Arrays.copyOf(coords, m);

        int[] bit = new int[m + 2];
        for (int i = 1; i <= n; i++) add(bit, lowerBound(uniq, salary[i]) + 1, 1);

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            if (type[i] == '!') {
                int k = arg1[i], x = arg2[i];
                if (salary[k] != x) {
                    add(bit, lowerBound(uniq, salary[k]) + 1, -1);
                    add(bit, lowerBound(uniq, x) + 1, 1);
                    salary[k] = x;
                }
            } else {
                int lo = lowerBound(uniq, arg1[i]);                    // first coord >= a
                int hi = upperBound(uniq, arg2[i]) - 1;                // last coord <= b
                int ans = lo > hi ? 0 : prefix(bit, hi + 1) - prefix(bit, lo);
                sb.append(ans).append('\n');
            }
        }
        System.out.print(sb);
    }

    static void add(int[] bit, int idx, int delta) {
        for (int j = idx; j < bit.length; j += j & -j) bit[j] += delta;
    }

    static int prefix(int[] bit, int idx) {
        int s = 0;
        for (int j = idx; j > 0; j -= j & -j) s += bit[j];
        return s;
    }

    static int lowerBound(int[] a, int x) {
        int lo = 0, hi = a.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (a[mid] < x) lo = mid + 1; else hi = mid;
        }
        return lo;
    }

    static int upperBound(int[] a, int x) {
        int lo = 0, hi = a.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (a[mid] <= x) lo = mid + 1; else hi = mid;
        }
        return lo;
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            int val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }

        char nextNonWhitespace() throws IOException {
            int c;
            do { c = in.read(); } while (c == ' ' || c == '\n' || c == '\r' || c == '\t');
            return (char) c;
        }
    }
}
