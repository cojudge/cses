import java.io.*;
import java.math.BigInteger;
import java.util.*;

/** Reference solution: Maximum Average Subarrays (CSES 3301). Upper/lower hull tangent queries. */
public class Main {
    static long[] pref;

    static int cmpSlope(int i, int a, int b) {
        BigInteger left = BigInteger.valueOf(pref[i] - pref[a]).multiply(BigInteger.valueOf(i - b));
        BigInteger right = BigInteger.valueOf(pref[i] - pref[b]).multiply(BigInteger.valueOf(i - a));
        return left.compareTo(right);
    }

    static int orientSign(int i, int a, int b) {
        BigInteger cross = BigInteger.valueOf(a - i).multiply(BigInteger.valueOf(pref[b] - pref[i]))
                .subtract(BigInteger.valueOf(b - i).multiply(BigInteger.valueOf(pref[a] - pref[i])));
        return cross.signum();
    }

    static int queryChain(ArrayList<Integer> chain, int i) {
        int m = chain.size();
        if (m == 1) return chain.get(0);
        int firstSign = 0;
        for (int k = 0; k + 1 < m; k++) {
            int s = orientSign(i, chain.get(k), chain.get(k + 1));
            if (s != 0) {
                firstSign = s;
                break;
            }
        }
        ArrayList<Integer> cand = new ArrayList<>();
        cand.add(chain.get(0));
        cand.add(chain.get(m - 1));
        if (firstSign != 0) {
            int lo = 0, hi = m - 2, ans = -1;
            while (lo <= hi) {
                int mid = (lo + hi) >>> 1;
                int s = orientSign(i, chain.get(mid), chain.get(mid + 1));
                if (s == 0 || (s > 0) != (firstSign > 0)) {
                    ans = mid;
                    hi = mid - 1;
                } else {
                    lo = mid + 1;
                }
            }
            if (ans != -1) {
                cand.add(chain.get(ans));
                cand.add(chain.get(ans + 1));
            } else {
                cand.add(chain.get(m - 2));
                cand.add(chain.get(m - 1));
            }
        }
        int best = cand.get(0);
        for (int j : cand) {
            int c = cmpSlope(i, j, best);
            if (c > 0 || (c == 0 && j < best)) best = j;
        }
        return best;
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        pref = new long[n + 1];
        for (int i = 1; i <= n; i++) pref[i] = pref[i - 1] + in.nextLong();

        ArrayList<Integer> upper = new ArrayList<>();
        ArrayList<Integer> lower = new ArrayList<>();
        upper.add(0);
        lower.add(0);
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= n; i++) {
            int candU = queryChain(upper, i);
            int candL = queryChain(lower, i);
            int best = candU;
            int c = cmpSlope(i, candL, candU);
            if (c > 0 || (c == 0 && candL < candU)) best = candL;
            if (i > 1) sb.append(' ');
            sb.append(i - best);

            while (upper.size() >= 2) {
                int sz = upper.size();
                int a = upper.get(sz - 2), b = upper.get(sz - 1);
                BigInteger left = BigInteger.valueOf(pref[b] - pref[a]).multiply(BigInteger.valueOf(i - b));
                BigInteger right = BigInteger.valueOf(pref[i] - pref[b]).multiply(BigInteger.valueOf(b - a));
                if (left.compareTo(right) <= 0) upper.remove(sz - 1);
                else break;
            }
            upper.add(i);
            while (lower.size() >= 2) {
                int sz = lower.size();
                int a = lower.get(sz - 2), b = lower.get(sz - 1);
                BigInteger left = BigInteger.valueOf(pref[b] - pref[a]).multiply(BigInteger.valueOf(i - b));
                BigInteger right = BigInteger.valueOf(pref[i] - pref[b]).multiply(BigInteger.valueOf(b - a));
                if (left.compareTo(right) >= 0) lower.remove(sz - 1);
                else break;
            }
            lower.add(i);
        }
        sb.append('\n');
        System.out.print(sb);
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException { return (int) nextLong(); }

        long nextLong() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            long val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
