import java.io.*;
import java.util.*;

/** Reference solution: Dynamic Connectivity (CSES 2133). Segment tree over time + rollback DSU, iterative traversal. */
public class Main {
    static int[] parent, size, histA, histB;
    static int histTop = 0, comps;
    static int[][] segEdges;  // per segment node: packed list of edge ids
    static int[] segCnt;
    static int[] ea, eb;

    static int find(int x) { while (parent[x] != x) x = parent[x]; return x; }

    static void unite(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return;
        if (size[a] < size[b]) { int t = a; a = b; b = t; }
        parent[b] = a; size[a] += size[b]; comps--;
        histA[histTop] = a; histB[histTop] = b; histTop++;
    }

    static void rollback(int to) {
        while (histTop > to) {
            histTop--;
            int a = histA[histTop], b = histB[histTop];
            parent[b] = b; size[a] -= size[b]; comps++;
        }
    }

    static void addEdge(int node, int l, int r, int ql, int qr, int id) {
        // iterative descent with an explicit stack
        int[] st = new int[64 * 3];
        int sp = 0;
        st[sp++] = node; st[sp++] = l; st[sp++] = r;
        while (sp > 0) {
            int rr = st[--sp], ll = st[--sp], v = st[--sp];
            if (qr < ll || rr < ql) continue;
            if (ql <= ll && rr <= qr) {
                if (segCnt[v] == segEdges[v].length) segEdges[v] = Arrays.copyOf(segEdges[v], Math.max(2, segEdges[v].length * 2));
                segEdges[v][segCnt[v]++] = id;
                continue;
            }
            int mid = (ll + rr) >> 1;
            st[sp++] = 2 * v; st[sp++] = ll; st[sp++] = mid;
            st[sp++] = 2 * v + 1; st[sp++] = mid + 1; st[sp++] = rr;
        }
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt(), k = nextInt();
        int T = k + 1; // times 0..k
        int maxE = m + k;
        ea = new int[maxE]; eb = new int[maxE];
        int[] from = new int[maxE], to = new int[maxE];
        HashMap<Long, Integer> open = new HashMap<>();
        int cnt = 0;
        for (int i = 0; i < m; i++) {
            int a = nextInt(), b = nextInt();
            ea[cnt] = a; eb[cnt] = b; from[cnt] = 0;
            open.put(Math.min(a, b) * 200003L + Math.max(a, b), cnt++);
        }
        for (int t = 1; t <= k; t++) {
            int type = nextInt(), a = nextInt(), b = nextInt();
            long key = Math.min(a, b) * 200003L + Math.max(a, b);
            if (type == 1) { ea[cnt] = a; eb[cnt] = b; from[cnt] = t; open.put(key, cnt++); }
            else { int id = open.remove(key); to[id] = t - 1; }
        }
        for (int id : open.values()) to[id] = k;
        segEdges = new int[4 * T][];
        segCnt = new int[4 * T];
        for (int i = 0; i < 4 * T; i++) segEdges[i] = new int[0];
        for (int id = 0; id < cnt; id++) if (from[id] <= to[id]) addEdge(1, 0, k, from[id], to[id], id);
        parent = new int[n + 1]; size = new int[n + 1];
        for (int i = 1; i <= n; i++) { parent[i] = i; size[i] = 1; }
        histA = new int[n]; histB = new int[n];
        comps = n;
        int[] ans = new int[T];
        // iterative DFS over the segment tree: state 0 = enter, 1 = exit
        int[] sv = new int[200], sl = new int[200], sr = new int[200], ss = new int[200], saved = new int[200];
        int sp = 0;
        sv[sp] = 1; sl[sp] = 0; sr[sp] = k; ss[sp] = 0; sp++;
        while (sp > 0) {
            int i = sp - 1, v = sv[i];
            if (ss[i] == 0) {
                ss[i] = 1;
                saved[i] = histTop;
                for (int j = 0; j < segCnt[v]; j++) unite(ea[segEdges[v][j]], eb[segEdges[v][j]]);
                if (sl[i] == sr[i]) { ans[sl[i]] = comps; continue; }
                int mid = (sl[i] + sr[i]) >> 1, l = sl[i], r = sr[i];
                // push right then left so that left is processed first
                sv[sp] = 2 * v + 1; sl[sp] = mid + 1; sr[sp] = r; ss[sp] = 0; sp++;
                sv[sp] = 2 * v; sl[sp] = l; sr[sp] = mid; ss[sp] = 0; sp++;
            } else {
                rollback(saved[i]);
                sp--;
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < T; t++) sb.append(ans[t]).append(t == T - 1 ? '\n' : ' ');
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
