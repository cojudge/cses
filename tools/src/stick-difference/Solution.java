import java.io.*;
import java.util.*;

/** Reference solution: Stick Difference (CSES 3401). Window sweep by width. */
public class Main {
    static long[] vals;
    static long[] cnts;
    static int Dnum;
    static long nSticks, mCuts;

    static long hiAt(long L) {
        long s = 0;
        for (int i = 0; i < Dnum; i++) {
            s += cnts[i] * (vals[i] / L);
            if (s > nSticks + mCuts) break;
        }
        long v = s - nSticks;
        return v > mCuts ? mCuts + 1 : v;
    }

    static final class Seg {
        long l, r, hi;

        Seg(long l, long r, long hi) {
            this.l = l;
            this.r = r;
            this.hi = hi;
        }
    }

    static final class State {
        long lo, hiLcap, w0, rcur, threshold;

        State(long lo, long hiLcap, long w0, long rcur, long threshold) {
            this.lo = lo;
            this.hiLcap = hiLcap;
            this.w0 = w0;
            this.rcur = rcur;
            this.threshold = threshold;
        }
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        nSticks = n;
        mCuts = m;
        long[] av = new long[n];
        long total = 0;
        for (int i = 0; i < n; i++) {
            av[i] = in.nextLong();
            total += av[i];
        }
        Arrays.sort(av);
        ArrayList<Long> vlist = new ArrayList<>();
        ArrayList<Long> clist = new ArrayList<>();
        for (long x : av) {
            if (!vlist.isEmpty() && vlist.get(vlist.size() - 1) == x) {
                clist.set(clist.size() - 1, clist.get(clist.size() - 1) + 1);
            } else {
                vlist.add(x);
                clist.add(1L);
            }
        }
        Dnum = vlist.size();
        vals = new long[Dnum];
        cnts = new long[Dnum];
        for (int i = 0; i < Dnum; i++) {
            vals[i] = vlist.get(i);
            cnts[i] = clist.get(i);
        }
        long minA = vals[0];
        long maxA = vals[Dnum - 1];

        // L0: largest L in [1, minA] with hi(L) >= m.
        long L0 = 0;
        {
            long lo = 1, hiBound = minA, ans = 0;
            while (lo <= hiBound) {
                long mid = lo + (hiBound - lo) / 2;
                if (hiAt(mid) >= m) {
                    ans = mid;
                    lo = mid + 1;
                } else {
                    hiBound = mid - 1;
                }
            }
            L0 = ans;
        }

        // hi(L) segments over [1, minA].
        ArrayList<Seg> segs = new ArrayList<>();
        if (L0 >= 1) segs.add(new Seg(1, L0, m));
        if (L0 < minA) {
            long startL = L0 + 1;
            PriorityQueue<long[]> pq = new PriorityQueue<>(Comparator.comparingLong(e -> e[0]));
            long[] curFloor = new long[Dnum];
            long curHi = 0;
            for (int i = 0; i < Dnum; i++) {
                long f = vals[i] / startL;
                curFloor[i] = f;
                curHi += cnts[i] * (f - 1);
                long nxt = f == 0 ? minA + 1 : vals[i] / f + 1;
                pq.add(new long[]{nxt, i});
            }
            long segStart = startL;
            while (segStart <= minA) {
                long nextChange = pq.peek()[0];
                long segEnd = Math.min(nextChange - 1, minA);
                if (segEnd >= segStart) segs.add(new Seg(segStart, segEnd, curHi));
                segStart = nextChange;
                if (segStart > minA) break;
                while (!pq.isEmpty() && pq.peek()[0] == segStart) {
                    long[] ev = pq.poll();
                    int idx = (int) ev[1];
                    long nf = vals[idx] / segStart;
                    curHi += cnts[idx] * (nf - curFloor[idx]);
                    curFloor[idx] = nf;
                    long nn = nf == 0 ? minA + 1 : vals[idx] / nf + 1;
                    pq.add(new long[]{nn, idx});
                }
            }
        }

        final long L0final = L0;
        java.util.function.LongUnaryOperator hiLookup = L -> {
            if (L <= L0final) return (long) m;
            int loI = 0, hiI = segs.size() - 1, found = segs.size() - 1;
            while (loI <= hiI) {
                int mid = (loI + hiI) >>> 1;
                if (segs.get(mid).l <= L) {
                    found = mid;
                    loI = mid + 1;
                } else {
                    hiI = mid - 1;
                }
            }
            return segs.get(found).hi;
        };
        long[] Lhi = new long[m + 2];
        for (int k = 1; k <= m; k++) {
            int loI = 0, hiI = segs.size() - 1, ansIdx = 0;
            while (loI <= hiI) {
                int mid = (loI + hiI) >>> 1;
                if (segs.get(mid).hi >= k) {
                    ansIdx = mid;
                    loI = mid + 1;
                } else {
                    hiI = mid - 1;
                }
            }
            Lhi[k] = segs.get(ansIdx).r;
        }

        // R sweep events.
        long Rlow = total / (n + (long) m);
        if (Rlow < 1) Rlow = 1;
        ArrayList<long[]> events = new ArrayList<>();  // {r, idx, newQ}
        long[] qcur = new long[Dnum];
        long lo = 0;
        TreeMap<Long, Integer> termCounts = new TreeMap<>();
        for (int i = 0; i < Dnum; i++) {
            long x = vals[i];
            long Rcur = Rlow;
            while (Rcur <= maxA) {
                long qq = (x + Rcur - 1) / Rcur;
                if (Rcur == Rlow) qcur[i] = qq;
                long segEnd = qq == 1 ? maxA : (x - 1) / (qq - 1);
                if (segEnd > maxA) segEnd = maxA;
                long nextR = segEnd + 1;
                if (nextR <= maxA) {
                    long nq = (x + nextR - 1) / nextR;
                    events.add(new long[]{nextR, i, nq});
                }
                Rcur = nextR;
                if (nextR > maxA) break;
            }
            lo += cnts[i] * (qcur[i] - 1);
            termCounts.merge(x / qcur[i], 1, Integer::sum);
        }
        events.sort(Comparator.comparingLong(e -> e[0]));

        ArrayList<State> states = new ArrayList<>();
        {
            int ei = 0;
            long curR = Rlow;
            while (curR <= maxA) {
                long Lcap = Math.min(termCounts.firstKey(), curR);
                if (Lcap >= 1) {
                    long hiL = hiLookup.applyAsLong(Lcap);
                    long w0 = curR - Lcap;
                    long thr = Math.max(Math.max(lo, hiL + 1), 1L);
                    states.add(new State(lo, hiL, w0, curR, thr));
                }
                if (ei >= events.size()) break;
                long nextR = events.get(ei)[0];
                if (nextR > maxA) break;
                while (ei < events.size() && events.get(ei)[0] == nextR) {
                    long[] ev = events.get(ei);
                    int idx = (int) ev[1];
                    long x = vals[idx];
                    long oldQ = qcur[idx];
                    long oldTerm = x / oldQ;
                    int c = termCounts.get(oldTerm);
                    if (c == 1) termCounts.remove(oldTerm);
                    else termCounts.put(oldTerm, c - 1);
                    lo += cnts[idx] * (ev[2] - oldQ);
                    qcur[idx] = ev[2];
                    termCounts.merge(x / ev[2], 1, Integer::sum);
                    ei++;
                }
                curR = nextR;
            }
        }

        final long INF64 = (long) 4e18;
        long[] answer = new long[m + 2];
        Arrays.fill(answer, INF64);

        // Regime II sweep.
        {
            ArrayList<State> byThr = new ArrayList<>(states);
            byThr.sort(Comparator.comparingLong(s -> s.threshold));
            int p = 0;
            long bestR = INF64;
            for (int k = 1; k <= m; k++) {
                while (p < byThr.size() && byThr.get(p).threshold <= k) {
                    bestR = Math.min(bestR, byThr.get(p).rcur);
                    p++;
                }
                if (bestR != INF64) answer[k] = bestR - Lhi[k];
            }
        }

        // Regime I sweep.
        {
            ArrayList<State> byW = new ArrayList<>(states);
            byW.sort(Comparator.comparingLong(s -> s.w0));
            Integer[] ksByAns = new Integer[m];
            for (int k = 1; k <= m; k++) ksByAns[k - 1] = k;
            final long[] ansRef = answer;
            Arrays.sort(ksByAns, Comparator.comparingLong(k -> ansRef[k]));
            TreeSet<Integer> unfinalized = new TreeSet<>();
            for (int k = 1; k <= m; k++) unfinalized.add(k);
            int ptr = 0;
            for (State st : byW) {
                long w = st.w0;
                while (ptr < ksByAns.length && ansRef[ksByAns[ptr]] <= w) {
                    unfinalized.remove(ksByAns[ptr]);
                    ptr++;
                }
                int L = (int) Math.max(st.lo, 1L);
                int Rr = (int) Math.min(st.hiLcap, (long) m);
                if (L > Rr) continue;
                Integer it = unfinalized.ceiling(L);
                while (it != null && it <= Rr) {
                    ansRef[it] = w;
                    Integer nxtIt = unfinalized.higher(it);
                    unfinalized.remove(it);
                    it = nxtIt;
                }
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int k = 1; k <= m; k++) {
            if (k > 1) sb.append(' ');
            sb.append(answer[k] >= INF64 / 2 ? 0 : answer[k]);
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
