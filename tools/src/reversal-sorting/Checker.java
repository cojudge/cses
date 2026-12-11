import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Reversal Sorting. Exit 0 = accepted. */
public class Main {
    static final class Tokens {
        private final String[] t;
        private int i = 0;
        Tokens(String file) throws IOException {
            String s = new String(Files.readAllBytes(Paths.get(file)));
            String trimmed = s.trim();
            t = trimmed.isEmpty() ? new String[0] : trimmed.split("\\s+");
        }
        boolean hasNext() { return i < t.length; }
        String next() {
            if (i >= t.length) throw new Reject("output ended too early");
            return t[i++];
        }
        long nextLong() {
            String s = next();
            try { return Long.parseLong(s); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(s) + "'"); }
        }
        int nextInt() { return (int) nextLong(); }
        void expectEnd() { if (hasNext()) throw new Reject("extra output after the answer: '" + abbrev(t[i]) + "'"); }
    }

    static final class Reject extends RuntimeException {
        Reject(String m) { super(m); }
    }

    static String abbrev(String s) { return s.length() > 40 ? s.substring(0, 40) + "..." : s; }

    // Implicit treap (by position) with lazy reversal, used to apply
    // up to n reversals to a length-n array in O((n + k) log n).
    static final class Node {
        int val;
        int pr;
        int sz = 1;
        boolean rev;
        Node l, r;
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
            if (l != null) l.rev ^= true;
            if (r != null) r.rev ^= true;
        }
    }

    static void split(Node t, int k, Node[] res) {
        if (t == null) {
            res[0] = res[1] = null;
            return;
        }
        push(t);
        if (getSize(t.l) >= k) {
            split(t.l, k, res);
            t.l = res[1];
            upd(t);
            res[1] = t;
        } else {
            split(t.r, k - getSize(t.l) - 1, res);
            t.r = res[0];
            upd(t);
            res[0] = t;
        }
    }

    static Node merge(Node a, Node b) {
        if (a == null) return b;
        if (b == null) return a;
        if (a.pr < b.pr) {
            push(a);
            a.r = merge(a.r, b);
            upd(a);
            return a;
        } else {
            push(b);
            b.l = merge(a, b.l);
            upd(b);
            return b;
        }
    }

    public static void main(String[] args) throws IOException {
        Tokens in = new Tokens("input.txt"), out = new Tokens("output.txt"), ans = new Tokens("answer.txt");
        try {
            check(in, out, ans);
        } catch (Reject r) {
            System.out.println("Wrong answer: " + r.getMessage());
            System.exit(1);
        }
        System.out.println("ok");
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt();
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = in.nextInt();

        long kLong = out.nextLong();
        if (kLong < 0 || kLong > n) throw new Reject("number of reversals must be between 0 and n, got " + kLong);
        int k = (int) kLong;
        int[][] reversals = new int[k][2];
        for (int i = 0; i < k; i++) {
            reversals[i][0] = out.nextInt();
            reversals[i][1] = out.nextInt();
            int a = reversals[i][0], b = reversals[i][1];
            if (a < 1 || b > n || a > b) throw new Reject("reversal interval out of range: " + a + " " + b);
        }
        out.expectEnd();

        Random rng = new Random(987654321L);
        Node root = null;
        for (int v : x) root = merge(root, new Node(v, rng.nextInt()));

        Node[] parts = new Node[2];
        for (int[] rev : reversals) {
            int a = rev[0], b = rev[1];
            split(root, a - 1, parts);
            Node left = parts[0];
            Node rest = parts[1];
            Node[] parts2 = new Node[2];
            split(rest, b - a + 1, parts2);
            Node mid = parts2[0];
            if (mid != null) mid.rev ^= true;
            root = merge(left, merge(mid, parts2[1]));
        }

        int expected = 1;
        ArrayDeque<Node> stack = new ArrayDeque<>();
        Node cur = root;
        while (cur != null || !stack.isEmpty()) {
            while (cur != null) {
                push(cur);
                stack.push(cur);
                cur = cur.l;
            }
            cur = stack.pop();
            if (cur.val != expected) {
                throw new Reject("array is not sorted after the reversals (position " + expected + " holds " + cur.val + ")");
            }
            expected++;
            cur = cur.r;
        }
    }
}
