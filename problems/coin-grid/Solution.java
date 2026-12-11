import java.io.*;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.List;

/** Reference solution: Coin Grid (CSES 1709). */
public class Main {
    static int n;
    static List<List<Integer>> adj; // row -> columns containing a coin
    static int[] matchCol;          // column -> matched row, or -1

    static boolean tryKuhn(int u, boolean[] seen) {
        for (int v : adj.get(u)) {
            if (seen[v]) continue;
            seen[v] = true;
            if (matchCol[v] == -1 || tryKuhn(matchCol[v], seen)) {
                matchCol[v] = u;
                return true;
            }
        }
        return false;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        n = nextInt(in);
        adj = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            String row = nextToken(in);
            List<Integer> cols = new ArrayList<>();
            for (int j = 0; j < n; j++) {
                if (row.charAt(j) == 'o') cols.add(j);
            }
            adj.add(cols);
        }

        matchCol = new int[n];
        java.util.Arrays.fill(matchCol, -1);
        int[] matchRow = new int[n];
        java.util.Arrays.fill(matchRow, -1);
        for (int u = 0; u < n; u++) {
            if (tryKuhn(u, new boolean[n])) {
                // refreshed below once all insertions are done
            }
        }
        for (int v = 0; v < n; v++) {
            if (matchCol[v] != -1) matchRow[matchCol[v]] = v;
        }

        // König's construction: Z is the set of vertices reachable by
        // alternating paths that start at free rows, use unmatched
        // edges from rows to columns and matched edges back. A minimum
        // vertex cover is (rows not in Z) together with (columns in Z).
        boolean[] visRow = new boolean[n];
        boolean[] visCol = new boolean[n];
        ArrayDeque<Integer> rowQueue = new ArrayDeque<>();
        ArrayDeque<Integer> colQueue = new ArrayDeque<>();
        for (int u = 0; u < n; u++) {
            if (matchRow[u] == -1) {
                visRow[u] = true;
                rowQueue.add(u);
            }
        }
        while (!rowQueue.isEmpty() || !colQueue.isEmpty()) {
            while (!rowQueue.isEmpty()) {
                int u = rowQueue.poll();
                for (int v : adj.get(u)) {
                    if (matchCol[v] == u) continue; // matched edge: not row->column
                    if (!visCol[v]) {
                        visCol[v] = true;
                        colQueue.add(v);
                    }
                }
            }
            while (!colQueue.isEmpty()) {
                int v = colQueue.poll();
                int u = matchCol[v];
                if (u != -1 && !visRow[u]) {
                    visRow[u] = true;
                    rowQueue.add(u);
                }
            }
        }

        List<String> moves = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            if (!visRow[i]) moves.add("1 " + (i + 1));
        }
        for (int j = 0; j < n; j++) {
            if (visCol[j]) moves.add("2 " + (j + 1));
        }

        StringBuilder out = new StringBuilder();
        out.append(moves.size()).append('\n');
        for (String move : moves) out.append(move).append('\n');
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
