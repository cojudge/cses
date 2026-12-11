import java.io.*;
import java.util.*;

/** Reference solution: Creating Offices (CSES 1752). Distance-state DP on tree. */
public class Main {
    static final int NEG = -1000000000;

    static int[] farthest(List<Integer>[] adj, int n, int src) {
        int[] dist = new int[n + 1];
        Arrays.fill(dist, -1);
        int[] stack = new int[Math.max(n, 1)];
        int sp = 0;
        int far = src;
        dist[src] = 0;
        stack[sp++] = src;
        while (sp > 0) {
            int u = stack[--sp];
            if (dist[u] > dist[far]) far = u;
            for (int v : adj[u]) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    stack[sp++] = v;
                }
            }
        }
        return new int[]{far, dist[far]};
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        long dInput = in.nextLong();
        List<Integer>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        for (int i = 0; i < n - 1; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            adj[a].add(b);
            adj[b].add(a);
        }
        if (n == 1) {
            System.out.print("1\n1\n");
            return;
        }

        int[] endA = farthest(adj, n, 1);
        int[] endB = farthest(adj, n, endA[0]);
        int diameter = endB[1];
        if (dInput > diameter) {
            System.out.print("1\n1\n");
            return;
        }
        int D = (int) dInput;

        // Root the tree at 1; reversed preorder is a postorder.
        int[] parent = new int[n + 1];
        int[] order = new int[n];
        int ordCnt = 0;
        int[] stack = new int[n];
        int sp = 0;
        parent[1] = -1;
        stack[sp++] = 1;
        while (sp > 0) {
            int u = stack[--sp];
            order[ordCnt++] = u;
            for (int v : adj[u]) {
                if (v != parent[u]) {
                    parent[v] = u;
                    stack[sp++] = v;
                }
            }
        }

        int W = D + 1;
        int[] dp = new int[(n + 1) * W];
        Arrays.fill(dp, NEG);
        long[] choiceFlat = new long[(n + 1) * W];
        Arrays.fill(choiceFlat, -1L);
        int[] Carr = new int[W + 2];
        int[] sufC = new int[W + 2];
        int[] argC = new int[W + 2];
        int[] sufA = new int[W + 2];
        int[] argA = new int[W + 2];
        int[] newDP = new int[W];
        int[] childStateForC = new int[W];

        for (int oi = n - 1; oi >= 0; oi--) {
            int u = order[oi];
            int baseU = u * W;
            dp[baseU] = 1;       // select u
            dp[baseU + D] = 0;   // do not select u
            for (int v : adj[u]) {
                if (v == parent[u]) continue;
                int baseV = v * W;
                Arrays.fill(Carr, NEG);
                childStateForC[D] = dp[baseV + D] >= dp[baseV + D - 1] ? D : D - 1;
                Carr[D] = Math.max(dp[baseV + D - 1], dp[baseV + D]);
                for (int c = 1; c < D; c++) {
                    Carr[c] = dp[baseV + c - 1];
                    childStateForC[c] = c - 1;
                }
                sufC[D + 1] = NEG;
                argC[D + 1] = -1;
                for (int k = D; k >= 0; k--) {
                    if (Carr[k] >= sufC[k + 1]) {
                        sufC[k] = Carr[k];
                        argC[k] = k;
                    } else {
                        sufC[k] = sufC[k + 1];
                        argC[k] = argC[k + 1];
                    }
                }
                sufA[D + 1] = NEG;
                argA[D + 1] = -1;
                for (int k = D; k >= 0; k--) {
                    int aval = dp[baseU + k];
                    if (aval >= sufA[k + 1]) {
                        sufA[k] = aval;
                        argA[k] = k;
                    } else {
                        sufA[k] = sufA[k + 1];
                        argA[k] = argA[k + 1];
                    }
                }
                Arrays.fill(newDP, NEG);
                for (int tp = 0; tp <= D; tp++) {
                    int best = NEG;
                    long bestPacked = -1;
                    int thresh1 = Math.max(tp, D - tp);
                    if (thresh1 <= D && dp[baseU + tp] != NEG && sufC[thresh1] != NEG) {
                        int val = dp[baseU + tp] + sufC[thresh1];
                        if (val > best) {
                            best = val;
                            int cbest = argC[thresh1];
                            int childState = cbest < D ? childStateForC[cbest] : childStateForC[D];
                            bestPacked = ((long) tp << 32) | (childState & 0xffffffffL);
                        }
                    }
                    if (tp >= 1) {
                        int thresh2 = Math.max(tp + 1, D - tp);
                        if (thresh2 <= D && Carr[tp] != NEG && sufA[thresh2] != NEG) {
                            int val = Carr[tp] + sufA[thresh2];
                            if (val > best) {
                                best = val;
                                int prevT = argA[thresh2];
                                bestPacked = ((long) prevT << 32) | (tp - 1);
                            }
                        }
                    }
                    newDP[tp] = best;
                    choiceFlat[baseV + tp] = bestPacked;
                }
                System.arraycopy(newDP, 0, dp, baseU, W);
            }
        }

        int rootBase = W;  // node 1
        int rootBestT = D;
        for (int t = 0; t <= D; t++) {
            if (dp[rootBase + t] > dp[rootBase + rootBestT]) rootBestT = t;
        }

        boolean[] selected = new boolean[n + 1];
        int[] stackNode = new int[n];
        int[] stackState = new int[n];
        int sp2 = 0;
        stackNode[sp2] = 1;
        stackState[sp2] = rootBestT;
        sp2++;
        int[] childBuf = new int[n];
        int[] chosenStates = new int[n];
        while (sp2 > 0) {
            sp2--;
            int u = stackNode[sp2];
            int stateT = stackState[sp2];
            int childCnt = 0;
            for (int v : adj[u]) {
                if (v != parent[u]) childBuf[childCnt++] = v;
            }
            int curT = stateT;
            for (int i = childCnt - 1; i >= 0; i--) {
                int v = childBuf[i];
                long packed = choiceFlat[v * W + curT];
                int prevT = (int) (packed >> 32);
                int childState = (int) packed;
                chosenStates[i] = childState;
                curT = prevT;
            }
            if (curT == 0) selected[u] = true;
            for (int i = 0; i < childCnt; i++) {
                stackNode[sp2] = childBuf[i];
                stackState[sp2] = chosenStates[i];
                sp2++;
            }
        }

        StringBuilder sb = new StringBuilder();
        int cnt = 0;
        for (int i = 1; i <= n; i++) if (selected[i]) cnt++;
        sb.append(cnt).append('\n');
        boolean first = true;
        for (int i = 1; i <= n; i++) {
            if (selected[i]) {
                if (!first) sb.append(' ');
                sb.append(i);
                first = false;
            }
        }
        if (cnt > 0) sb.append('\n');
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
