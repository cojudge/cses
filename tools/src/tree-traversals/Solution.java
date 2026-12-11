import java.io.*;

/** Reference solution: Tree Traversals (CSES 1702). Rebuild children, then postorder. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int[] preorder = new int[n];
        int[] inorder = new int[n];
        for (int i = 0; i < n; i++) preorder[i] = in.nextInt();
        for (int i = 0; i < n; i++) inorder[i] = in.nextInt();
        if (n == 0) {
            System.out.print("\n");
            return;
        }

        // Labels are node numbers 1..n; pos[v] is v's inorder index.
        int[] pos = new int[n + 1];
        for (int i = 0; i < n; i++) pos[inorder[i]] = i;
        int[] left = new int[n + 1];
        int[] right = new int[n + 1];

        // Rebuild children with an explicit stack of traversal segments
        // (preorder range + inorder range). The root of a segment is its
        // first preorder value; its inorder position splits the segment
        // into left and right subtrees. The heap-held stack avoids any
        // recursion-depth problems on chain-shaped trees.
        int[] stPreL = new int[n + 1];
        int[] stPreR = new int[n + 1];
        int[] stInL = new int[n + 1];
        int[] stInR = new int[n + 1];
        int sp = 0;
        stPreL[sp] = 0;
        stPreR[sp] = n - 1;
        stInL[sp] = 0;
        stInR[sp] = n - 1;
        sp++;
        while (sp > 0) {
            sp--;
            int preL = stPreL[sp], preR = stPreR[sp];
            int inL = stInL[sp], inR = stInR[sp];
            int root = preorder[preL];
            int leftSize = pos[root] - inL;
            if (leftSize > 0) {
                left[root] = preorder[preL + 1];
                stPreL[sp] = preL + 1;
                stPreR[sp] = preL + leftSize;
                stInL[sp] = inL;
                stInR[sp] = inL + leftSize - 1;
                sp++;
            }
            if (leftSize < inR - inL) {
                right[root] = preorder[preL + 1 + leftSize];
                stPreL[sp] = preL + 1 + leftSize;
                stPreR[sp] = preR;
                stInL[sp] = inL + leftSize + 1;
                stInR[sp] = inR;
                sp++;
            }
        }

        // Postorder: a root-right-left preorder reversed is
        // left-right-root postorder.
        int[] order = new int[n];
        int ordCnt = 0;
        int[] stack = new int[n];
        int sp2 = 0;
        stack[sp2++] = preorder[0];
        while (sp2 > 0) {
            int u = stack[--sp2];
            order[ordCnt++] = u;
            if (left[u] != 0) stack[sp2++] = left[u];
            if (right[u] != 0) stack[sp2++] = right[u];
        }
        StringBuilder sb = new StringBuilder();
        for (int i = n - 1; i >= 0; i--) {
            if (sb.length() > 0) sb.append(' ');
            sb.append(order[i]);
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
