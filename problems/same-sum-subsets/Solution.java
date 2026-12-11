import java.io.*;
import java.util.Arrays;
import java.util.HashMap;

/**
 * Reference solution: Same Sum Subsets (CSES 3425).
 *
 * The constraint sum(x) <= 2^n - 2 guarantees (pigeonhole) two
 * distinct subsets with equal sum; removing their intersection
 * gives two disjoint non-empty equal-sum subsets. We find a
 * collision by (1) an incremental subset-sum hash map (capped),
 * then (2) signed (+1/0/-1) assignment DP over the smaller half
 * (collisions within it, or matched against the other half by a
 * budgeted DFS), and finally (3) the incremental map uncapped.
 * Two signed assignments with the same sum yield the disjoint
 * parts (plus1 + minus2) and (minus1 + plus2).
 */
public class Main {
    static int n;
    static long[] xs; // sorted ascending
    static long resA, resB;

    static boolean extractFromMasks(long maskX, long maskY) {
        long a = maskX & ~maskY;
        long b = maskY & ~maskX;
        if (a == 0 || b == 0) return false;
        long sa = 0, sb = 0;
        for (int i = 0; i < n; i++) {
            if ((a >> i & 1L) != 0) sa += xs[i];
            if ((b >> i & 1L) != 0) sb += xs[i];
        }
        if (sa != sb || sa == 0) return false;
        resA = a;
        resB = b;
        return true;
    }

    static boolean incremental(long cap) {
        HashMap<Long, Long> mp = new HashMap<>();
        mp.put(0L, 0L);
        long[] keys = new long[1 << 20];
        long[] vals = new long[1 << 20];
        for (int i = 0; i < n; i++) {
            long v = xs[i];
            int sz = mp.size();
            if (sz > keys.length) {
                keys = Arrays.copyOf(keys, keys.length * 2);
                vals = Arrays.copyOf(vals, vals.length * 2);
            }
            int t = 0;
            for (java.util.Map.Entry<Long, Long> e : mp.entrySet()) {
                keys[t] = e.getKey();
                vals[t] = e.getValue();
                t++;
            }
            for (int k = 0; k < t; k++) {
                long ns = keys[k] + v;
                long nmask = vals[k] | (1L << i);
                Long existing = mp.get(ns);
                if (existing != null) {
                    if (extractFromMasks(nmask, existing)) return true;
                } else {
                    mp.put(ns, nmask);
                    if (mp.size() > cap) return false;
                }
            }
        }
        return false;
    }

    // Signed-assignment DP over the first half (smallest elements).
    // Fills map: signed sum -> {plusMask, minusMask}. Returns true
    // if a collision (solution) is found inside the half.
    static boolean signedHalfDp(int halfSize, HashMap<Long, long[]> map, long cap) {
        map.put(0L, new long[] {0, 0});
        long[] sKeys = new long[1 << 20];
        long[][] sVals = new long[1 << 20][];
        for (int ii = 0; ii < halfSize; ii++) {
            int idx = ii;
            long v = xs[idx];
            int sz = map.size();
            if (sz > sKeys.length) {
                sKeys = Arrays.copyOf(sKeys, sKeys.length * 2);
                sVals = Arrays.copyOf(sVals, sVals.length * 2);
            }
            int t = 0;
            for (java.util.Map.Entry<Long, long[]> e : map.entrySet()) {
                sKeys[t] = e.getKey();
                sVals[t] = e.getValue();
                t++;
            }
            for (int k = 0; k < t; k++) {
                long s = sKeys[k];
                long plus = sVals[k][0], minus = sVals[k][1];
                // +v
                long ns1 = s + v;
                long[] cur1 = new long[] {plus | (1L << idx), minus};
                long[] ex1 = map.get(ns1);
                if (ex1 != null) {
                    if (extractFromMasks(cur1[0] | ex1[1], cur1[1] | ex1[0])) return true;
                } else {
                    map.put(ns1, cur1);
                    if (map.size() > cap) return false;
                }
                // -v
                long ns2 = s - v;
                long[] cur2 = new long[] {plus, minus | (1L << idx)};
                long[] ex2 = map.get(ns2);
                if (ex2 != null) {
                    if (extractFromMasks(cur2[0] | ex2[1], cur2[1] | ex2[0])) return true;
                } else {
                    map.put(ns2, cur2);
                    if (map.size() > cap) return false;
                }
            }
        }
        return false;
    }

    // DFS over signed assignments of the second half, looking up
    // negated sums in the first half's map. Budgeted node count.
    static long dfsBudget;
    static HashMap<Long, long[]> firstHalfMap;

    static boolean dfsCross(int pos, int halfStart, long sum, long plus, long minus) {
        if (dfsBudget-- <= 0) return false;
        long[] hit = firstHalfMap.get(-sum);
        if (hit != null) {
            if (extractFromMasks(plus | hit[0], minus | hit[1])) return true;
        }
        if (pos >= n) return false;
        int idx = pos;
        if (dfsCross(pos + 1, halfStart, sum + xs[idx], plus | (1L << idx), minus)) return true;
        if (dfsCross(pos + 1, halfStart, sum, plus, minus)) return true;
        if (dfsCross(pos + 1, halfStart, sum - xs[idx], plus, minus | (1L << idx))) return true;
        return false;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        n = nextInt(in);
        long[] x = new long[n];
        for (int i = 0; i < n; i++) x[i] = nextLong(in);
        Arrays.sort(x);
        xs = x;

        boolean found = incremental(2_000_000L);
        int halfSize = n / 2;
        HashMap<Long, long[]> signedMap = new HashMap<>();
        if (!found) {
            found = signedHalfDp(halfSize, signedMap, 6_000_000L);
        }
        if (!found && halfSize < n) {
            firstHalfMap = signedMap;
            dfsBudget = 200_000_000L;
            found = dfsCross(halfSize, halfSize, 0, 0, 0);
        }
        if (!found) found = incremental(Long.MAX_VALUE);

        if (!found) {
            System.out.println("IMPOSSIBLE");
            return;
        }
        StringBuilder out = new StringBuilder();
        appendSubset(out, resA);
        appendSubset(out, resB);
        System.out.print(out);
    }

    static void appendSubset(StringBuilder out, long mask) {
        int cnt = Long.bitCount(mask);
        out.append(cnt).append('\n');
        boolean first = true;
        for (int i = 0; i < n; i++) {
            if ((mask >> i & 1L) != 0) {
                if (!first) out.append(' ');
                out.append(xs[i]);
                first = false;
            }
        }
        out.append('\n');
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
