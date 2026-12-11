import java.io.*;
import java.util.ArrayList;
import java.util.List;
import java.util.Random;

/**
 * Reference solution: Reversal Sorting (CSES 2075).
 *
 * For i = 1..n, reverse the subarray from position i to wherever
 * value i currently sits, bringing i into place; at most one reversal
 * per position, so at most n reversals in total. The current sequence
 * is maintained in an implicit treap with lazy reversal and parent
 * pointers, giving the current index of any value in O(log n).
 */
public class Main {
    static final class Node {
        int val;
        int pr;
        int sz = 1;
        boolean rev;
        Node l, r, p;

        Node(int val, int pr) {
            this.val = val;
            this.pr = pr;
        }
    }

    static int getSize(Node t) {
        return t == null ? 0 : t.sz;
    }

    static void upd(Node t) {
        if (t != null) t.sz = 1 + getSize(t.l) + getSize(t.r);
    }

    static void push(Node t) {
        if (t != null && t.rev) {
            t.rev = false;
            Node l = t.l, r = t.r;
            t.l = r;
            t.r = l;
            if (l != null) {
                l.rev ^= true;
                l.p = t;
            }
            if (r != null) {
                r.rev ^= true;
                r.p = t;
            }
        }
    }

    // Split first k nodes into res[0], the rest into res[1].
    static void split(Node t, int k, Node[] res) {
        if (t == null) {
            res[0] = res[1] = null;
            return;
        }
        push(t);
        if (getSize(t.l) >= k) {
            split(t.l, k, res);
            t.l = res[1];
            if (t.l != null) t.l.p = t;
            upd(t);
            res[1] = t;
            t.p = null;
            if (res[0] != null) res[0].p = null;
        } else {
            split(t.r, k - getSize(t.l) - 1, res);
            t.r = res[0];
            if (t.r != null) t.r.p = t;
            upd(t);
            res[0] = t;
            t.p = null;
            if (res[1] != null) res[1].p = null;
        }
    }

    static Node merge(Node a, Node b) {
        if (a == null) {
            if (b != null) b.p = null;
            return b;
        }
        if (b == null) {
            a.p = null;
            return a;
        }
        if (a.pr < b.pr) {
            push(a);
            a.r = merge(a.r, b);
            if (a.r != null) a.r.p = a;
            upd(a);
            a.p = null;
            return a;
        } else {
            push(b);
            b.l = merge(a, b.l);
            if (b.l != null) b.l.p = b;
            upd(b);
            b.p = null;
            return b;
        }
    }

    // Current 0-based index of a node, via parent pointers.
    static int findIndex(Node node) {
        List<Node> path = new ArrayList<>();
        for (Node cur = node; cur != null; cur = cur.p) path.add(cur);
        for (int i = path.size() - 1; i >= 0; i--) push(path.get(i));
        int index = getSize(node.l);
        for (Node cur = node; cur.p != null; cur = cur.p) {
            if (cur == cur.p.r) index += 1 + getSize(cur.p.l);
        }
        return index;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = nextInt(in);

        Random rng = new Random(123456789L);
        Node[] byValue = new Node[n + 1];
        Node root = null;
        for (int v : x) {
            Node nd = new Node(v, rng.nextInt());
            byValue[v] = nd;
            root = merge(root, nd);
        }

        List<int[]> reversals = new ArrayList<>();
        Node[] parts = new Node[2];
        for (int value = 1; value <= n; value++) {
            int pos = findIndex(byValue[value]);
            if (pos == value - 1) continue;
            reversals.add(new int[] {value, pos + 1});
            split(root, value - 1, parts);
            Node left = parts[0];
            Node rest = parts[1];
            Node[] parts2 = new Node[2];
            split(rest, pos - (value - 1) + 1, parts2);
            Node mid = parts2[0];
            if (mid != null) mid.rev ^= true;
            root = merge(left, merge(mid, parts2[1]));
        }

        StringBuilder out = new StringBuilder();
        out.append(reversals.size()).append('\n');
        for (int[] rev : reversals) {
            out.append(rev[0]).append(' ').append(rev[1]).append('\n');
        }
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
