## Approach

For pieces confined to a window `[L, R]`, stick `x` can be split into any number of pieces between `ceil(x/R)` and `floor(x/L)` (when that interval is nonempty), so achievable cut totals form the interval `[lo(R), hi(L)]` with `lo` depending only on `R` and `hi` only on `L`; feasibility of width `W` for `k` cuts is: some `R` has `lo(R) <= k <= hi(R - W)`. The function `hi(L)` is a decreasing step function: it is capped at `m` for small `L`, and for larger `L` a priority-queue sweep over stick breakpoints enumerates its segments in total `O((n + m) log n)` time after binary-search pruning. Sweeping `R` similarly (skipping `R < total/(n+m)`, where `lo(R) > m`) enumerates states where `lo` and `Lcap(R) = min_i floor(a_i / ceil(a_i/R))` are constant. For each state, small `k` up to `hi(Lcap)` are answered by the constant width `R - Lcap`, and larger `k` by `min_R R - Lhi(k)` where `Lhi(k)` is the largest `L` with `hi(L) >= k`; both regimes are combined by sweeping states in width/threshold order.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<long long> av(n);
    long long total = 0;
    for (int i = 0; i < n; i++) {
        cin >> av[i];
        total += av[i];
    }
    sort(av.begin(), av.end());
    vector<long long> vals;
    vector<long long> cnts;
    for (long long x : av) {
        if (!vals.empty() && vals.back() == x) cnts.back()++;
        else {
            vals.push_back(x);
            cnts.push_back(1);
        }
    }
    int Dnum = (int)vals.size();
    long long minA = vals.front();
    long long maxA = vals.back();

    // For a window [L, R], stick x admits cut counts in the interval
    // [ceil(x/R)-1, floor(x/L)-1] (when nonempty), summed over sticks
    // into [lo(R), hi(L)] with lo depending only on R and hi only on L.
    // Feasibility of width W for a given k is: exists R with
    // lo(R) <= k <= hi(R - W).
    auto hiAt = [&](long long L) -> long long {
        __int128 s = 0;
        for (int i = 0; i < Dnum; i++) {
            s += (__int128)cnts[i] * (vals[i] / L);
            if (s > (__int128)n + m) break;
        }
        long long v = (long long)s - n;
        return v > m ? m + 1 : v;
    };

    // L0 = largest L in [1, minA] with hi(L) >= m (hi is nonincreasing).
    long long L0 = 0;
    {
        long long lo = 1, hiBound = minA, ans = 0;
        while (lo <= hiBound) {
            long long mid = lo + (hiBound - lo) / 2;
            if (hiAt(mid) >= m) {
                ans = mid;
                lo = mid + 1;
            } else {
                hiBound = mid - 1;
            }
        }
        L0 = ans;
    }

    // hi(L) segments over [1, minA]. For L <= L0 the value is capped at
    // m (stored). For L > L0, sweep L increasing with a priority queue
    // of next breakpoints; each distinct stick's floor drops O(sqrt)
    // times before L0 pruning, and after L0 the total drop of hi is
    // at most m, so the sweep is O((n + m) log Dnum).
    struct Seg {
        long long l, r, hi;
    };
    vector<Seg> segs;
    if (L0 >= 1) segs.push_back({1, L0, m});
    if (L0 < minA) {
        long long startL = L0 + 1;
        using Node = pair<long long, int>;  // (nextL, distinct idx)
        priority_queue<Node, vector<Node>, greater<Node>> pq;
        vector<long long> curFloor(Dnum);
        long long curHi = 0;
        for (int i = 0; i < Dnum; i++) {
            long long f = vals[i] / startL;
            curFloor[i] = f;
            curHi += cnts[i] * (f - 1);
            long long nxt = (f == 0 ? minA + 1 : vals[i] / f + 1);
            pq.push({nxt, i});
        }
        long long segStart = startL;
        while (segStart <= minA) {
            long long nextChange = get<0>(pq.top());
            long long segEnd = min(nextChange - 1, minA);
            if (segEnd >= segStart) segs.push_back({segStart, segEnd, curHi});
            segStart = nextChange;
            if (segStart > minA) break;
            while (!pq.empty() && get<0>(pq.top()) == segStart) {
                auto [nl, idx] = pq.top();
                pq.pop();
                long long nf = vals[idx] / segStart;
                curHi += cnts[idx] * (nf - curFloor[idx]);
                curFloor[idx] = nf;
                long long nn = (nf == 0 ? minA + 1 : vals[idx] / nf + 1);
                pq.push({nn, idx});
            }
        }
    }

    auto hiLookup = [&](long long L) -> long long {
        if (L <= L0) return m;
        int loI = 0, hiI = (int)segs.size() - 1, found = (int)segs.size() - 1;
        while (loI <= hiI) {
            int mid = (loI + hiI) / 2;
            if (segs[mid].l <= L) {
                found = mid;
                loI = mid + 1;
            } else {
                hiI = mid - 1;
            }
        }
        return segs[found].hi;
    };
    // Lhi[k] = largest L with hi(L) >= k: binary search over segment his.
    vector<long long> Lhi(m + 2, 1);
    for (int k = 1; k <= m; k++) {
        int loI = 0, hiI = (int)segs.size() - 1, ansIdx = 0;
        while (loI <= hiI) {
            int mid = (loI + hiI) / 2;
            if (segs[mid].hi >= k) {
                ansIdx = mid;
                loI = mid + 1;
            } else {
                hiI = mid - 1;
            }
        }
        Lhi[k] = segs[ansIdx].r;
    }

    // R sweep for R >= Rlow. q_i(R) = ceil(a_i / R); lo = sum cnt*(q_i-1);
    // Lmax(R) = min_i floor(a_i / q_i). Events at R breakpoints per
    // distinct stick, total O(n + m) after pruning R < total/(n+m)
    // (there q_i is so large that lo > m).
    long long Rlow = total / (n + m);
    if (Rlow < 1) Rlow = 1;
    struct Event {
        long long r;
        int idx;
        long long newQ;
    };
    vector<Event> events;
    vector<long long> qcur(Dnum);
    long long lo = 0;
    multiset<long long> termSet;
    for (int i = 0; i < Dnum; i++) {
        long long x = vals[i];
        long long Rcur = Rlow;
        while (Rcur <= maxA) {
            long long qq = (x + Rcur - 1) / Rcur;
            if (Rcur == Rlow) qcur[i] = qq;
            long long segEnd = (qq == 1) ? maxA : (x - 1) / (qq - 1);
            if (segEnd > maxA) segEnd = maxA;
            long long nextR = segEnd + 1;
            if (nextR <= maxA) {
                long long nq = (x + nextR - 1) / nextR;
                events.push_back({nextR, i, nq});
            }
            Rcur = nextR;
            if (nextR > maxA) break;
        }
        lo += cnts[i] * (qcur[i] - 1);
        termSet.insert(x / qcur[i]);
    }
    sort(events.begin(), events.end(),
         [](const Event& A, const Event& B) { return A.r < B.r; });

    struct State {
        long long lo;
        long long hiLcap;
        long long W0;
        long long Rcur;
        long long threshold;  // max(lo, hiLcap + 1)
    };
    vector<State> states;
    states.reserve(events.size() + 1);
    size_t ei = 0;
    long long curR = Rlow;
    while (curR <= maxA) {
        long long Lcap = min(*termSet.begin(), curR);
        if (Lcap >= 1) {
            long long hiL = hiLookup(Lcap);
            long long W0 = curR - Lcap;
            long long thr = max({lo, hiL + 1, 1LL});
            states.push_back({lo, hiL, W0, curR, thr});
        }
        if (ei >= events.size()) break;
        long long nextR = events[ei].r;
        if (nextR > maxA) break;
        while (ei < events.size() && events[ei].r == nextR) {
            auto& ev = events[ei];
            long long x = vals[ev.idx];
            long long oldQ = qcur[ev.idx];
            auto it = termSet.find(x / oldQ);
            if (it != termSet.end()) termSet.erase(it);
            lo += cnts[ev.idx] * (ev.newQ - oldQ);
            qcur[ev.idx] = ev.newQ;
            termSet.insert(x / ev.newQ);
            ei++;
        }
        curR = nextR;
    }

    const long long INF64 = (long long)4e18;
    vector<long long> answer(m + 2, INF64);

    // Regime II: for k beyond hi(Lcap), best width = (min Rcur over
    // states with threshold <= k) - Lhi[k]. Sweep k increasing.
    {
        vector<State> byThr = states;
        sort(byThr.begin(), byThr.end(),
             [](const State& A, const State& B) { return A.threshold < B.threshold; });
        size_t p = 0;
        long long bestR = INF64;
        for (int k = 1; k <= m; k++) {
            while (p < byThr.size() && byThr[p].threshold <= k) {
                bestR = min(bestR, byThr[p].Rcur);
                p++;
            }
            if (bestR != INF64) answer[k] = bestR - Lhi[k];
        }
    }

    // Regime I: constant width W0 over k in [lo, hi(Lcap)] per state.
    // Process states by increasing W0; finalize ks whose regime-II
    // answer is already <= W0, and claim the rest inside the interval.
    {
        vector<State> byW = states;
        sort(byW.begin(), byW.end(),
             [](const State& A, const State& B) { return A.W0 < B.W0; });
        vector<int> ksByAns;
        ksByAns.reserve(m);
        for (int k = 1; k <= m; k++) ksByAns.push_back(k);
        sort(ksByAns.begin(), ksByAns.end(),
             [&](int A, int B) { return answer[A] < answer[B]; });
        set<int> unfinalized;
        for (int k = 1; k <= m; k++) unfinalized.insert(k);
        size_t ptr = 0;
        for (auto& st : byW) {
            long long w = st.W0;
            while (ptr < ksByAns.size() && answer[ksByAns[ptr]] <= w) {
                unfinalized.erase(ksByAns[ptr]);
                ptr++;
            }
            long long L = max(st.lo, 1LL);
            long long Rr = min(st.hiLcap, (long long)m);
            if (L > Rr) continue;
            auto it = unfinalized.lower_bound((int)L);
            while (it != unfinalized.end() && *it <= Rr) {
                answer[*it] = w;
                it = unfinalized.erase(it);
            }
        }
    }

    for (int k = 1; k <= m; k++) {
        if (k > 1) cout << ' ';
        cout << (answer[k] >= INF64 / 2 ? 0 : answer[k]);
    }
    cout << '\n';
}
```
