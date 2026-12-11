import java.io.*;

/** Reference solution: Permutation Subsequence (CSES 3404). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int m = nextInt(in);
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = nextInt(in);
        int[] posInB = new int[Math.max(n, m) + 1];
        java.util.Arrays.fill(posInB, -1);
        for (int i = 0; i < m; i++) {
            int v = nextInt(in);
            posInB[v] = i;
        }

        // Walk the common values in a-order and look at their
        // positions in b. A common subsequence is exactly a set of
        // values increasing in both orders, i.e. an increasing
        // subsequence of this position sequence.
        int[] commonValues = new int[n];
        int[] seq = new int[n];
        int len = 0;
        for (int v : a) {
            if (v <= m && posInB[v] != -1) {
                commonValues[len] = v;
                seq[len] = posInB[v];
                len++;
            }
        }

        // Longest strictly increasing subsequence with parent pointers
        // for reconstruction (patience sorting on tail indices).
        int[] tailIdx = new int[len];
        int[] parent = new int[len];
        int tails = 0;
        for (int i = 0; i < len; i++) {
            parent[i] = -1;
            int lo = 0, hi = tails;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (seq[tailIdx[mid]] < seq[i]) lo = mid + 1;
                else hi = mid;
            }
            if (lo > 0) parent[i] = tailIdx[lo - 1];
            if (lo == tails) tailIdx[tails++] = i;
            else tailIdx[lo] = i;
        }

        int answerLen = tails;
        int[] answer = new int[answerLen];
        int cur = answerLen > 0 ? tailIdx[answerLen - 1] : -1;
        for (int i = answerLen - 1; i >= 0; i--) {
            answer[i] = commonValues[cur];
            cur = parent[cur];
        }

        StringBuilder out = new StringBuilder();
        out.append(answerLen).append('\n');
        for (int i = 0; i < answerLen; i++) {
            if (i > 0) out.append(' ');
            out.append(answer[i]);
        }
        out.append('\n');
        System.out.print(out);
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
