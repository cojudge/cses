import java.io.*;
import java.util.ArrayList;

/**
 * Reference solution: Grid Coloring II (CSES 3312).
 *
 * Each cell chooses one of its two allowed colors (the ones different
 * from the original), encoded by a boolean variable. Adjacent cells
 * must not both take a common allowed color c: that is a binary
 * clause over the two variables. The whole problem is a 2-SAT
 * instance; satisfiability is decided with Kosaraju's algorithm.
 */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int m = nextInt(in);
        int[][] orig = new int[n][m];
        for (int i = 0; i < n; i++) {
            String row = nextToken(in);
            for (int j = 0; j < m; j++) orig[i][j] = row.charAt(j) - 'A';
        }

        int cells = n * m;
        int[][] allowed = new int[cells][2];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                int id = i * m + j;
                int k = 0;
                for (int c = 0; c < 3; c++) if (c != orig[i][j]) allowed[id][k++] = c;
            }
        }

        int nodes = 2 * cells;
        ArrayList<Integer>[] adj = new ArrayList[nodes];
        ArrayList<Integer>[] radj = new ArrayList[nodes];
        for (int i = 0; i < nodes; i++) {
            adj[i] = new ArrayList<>();
            radj[i] = new ArrayList<>();
        }
        java.util.function.BiConsumer<Integer, Integer> addImp = (a, b) -> {
            adj[a].add(b);
            radj[b].add(a);
        };

        int[][] dirs = {{1, 0}, {0, 1}};
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                int u = i * m + j;
                for (int[] d : dirs) {
                    int ni = i + d[0], nj = j + d[1];
                    if (ni >= n || nj >= m) continue;
                    int v = ni * m + nj;
                    for (int c = 0; c < 3; c++) {
                        if (c == orig[i][j] || c == orig[ni][nj]) continue;
                        int bu = (allowed[u][0] == c) ? 0 : 1;
                        int bv = (allowed[v][0] == c) ? 0 : 1;
                        int lu = 2 * u + bu;
                        int lv = 2 * v + bv;
                        // not (u=c and v=c): lu -> not lv, lv -> not lu
                        addImp.accept(lu, lv ^ 1);
                        addImp.accept(lv, lu ^ 1);
                    }
                }
            }
        }

        // Kosaraju first pass (iterative DFS for finish order).
        boolean[] visited = new boolean[nodes];
        int[] order = new int[nodes];
        int orderLen = 0;
        int[] stack = new int[nodes * 2];
        int[] itidx = new int[nodes * 2];
        for (int s = 0; s < nodes; s++) {
            if (visited[s]) continue;
            int sp = 0;
            stack[sp] = s;
            itidx[sp] = 0;
            sp++;
            visited[s] = true;
            while (sp > 0) {
                int node = stack[sp - 1];
                int ii = itidx[sp - 1];
                if (ii < adj[node].size()) {
                    itidx[sp - 1] = ii + 1;
                    int nxt = adj[node].get(ii);
                    if (!visited[nxt]) {
                        visited[nxt] = true;
                        stack[sp] = nxt;
                        itidx[sp] = 0;
                        sp++;
                    }
                } else {
                    order[orderLen++] = node;
                    sp--;
                }
            }
        }

        // Second pass on the reversed graph.
        int[] comp = new int[nodes];
        java.util.Arrays.fill(comp, -1);
        int compCnt = 0;
        int[] stack2 = new int[nodes];
        for (int oi = orderLen - 1; oi >= 0; oi--) {
            int s = order[oi];
            if (comp[s] != -1) continue;
            int sp = 0;
            stack2[sp++] = s;
            comp[s] = compCnt;
            while (sp > 0) {
                int node = stack2[--sp];
                for (int w : radj[node]) {
                    if (comp[w] == -1) {
                        comp[w] = compCnt;
                        stack2[sp++] = w;
                    }
                }
            }
            compCnt++;
        }

        boolean impossible = false;
        int[] value = new int[cells];
        for (int v = 0; v < cells; v++) {
            if (comp[2 * v] == comp[2 * v + 1]) {
                impossible = true;
                break;
            }
            value[v] = comp[2 * v + 1] > comp[2 * v] ? 1 : 0;
        }
        if (impossible) {
            System.out.println("IMPOSSIBLE");
            return;
        }

        StringBuilder out = new StringBuilder();
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                int id = i * m + j;
                out.append((char) ('A' + allowed[id][value[id]]));
            }
            out.append('\n');
        }
        System.out.print(out);
    }

    static String nextToken(DataInputStream in) throws IOException {
        int b = in.read();
        while (b != -1 && b <= ' ') b = in.read();
        StringBuilder sb = new StringBuilder();
        while (b != -1 && b > ' ') {
            sb.append((char) b);
            b = in.read();
        }
        return sb.toString();
    }

    static int nextInt(DataInputStream in) throws IOException {
        return Integer.parseInt(nextToken(in));
    }
}
