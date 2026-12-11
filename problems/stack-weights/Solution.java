import java.io.*;

/** Reference solution: Stack Weights (CSES 2425). */
public class Main {
    static int[] mn, mx, lazy;

    static void apply(int node, int delta) {
        mn[node] += delta;
        mx[node] += delta;
        lazy[node] += delta;
    }

    static void push(int node) {
        if (lazy[node] != 0) {
            apply(node * 2, lazy[node]);
            apply(node * 2 + 1, lazy[node]);
            lazy[node] = 0;
        }
    }

    static void pull(int node) {
        mn[node] = Math.min(mn[node * 2], mn[node * 2 + 1]);
        mx[node] = Math.max(mx[node * 2], mx[node * 2 + 1]);
    }

    static void update(int node, int l, int r, int ql, int qr, int delta) {
        if (qr < l || r < ql) return;
        if (ql <= l && r <= qr) {
            apply(node, delta);
            return;
        }
        push(node);
        int mid = (l + r) / 2;
        update(node * 2, l, mid, ql, qr, delta);
        update(node * 2 + 1, mid + 1, r, ql, qr, delta);
        pull(node);
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int size = 4 * Math.max(1, n) + 5;
        mn = new int[size];
        mx = new int[size];
        lazy = new int[size];

        // Balance[k] = (#left coins >= k) - (#right coins >= k).
        // Moving coin c to the left adds +1 to Balance[1..c], to the
        // right adds -1. The left-minus-right weight difference is a
        // positive combination of the Balance values (with the gaps
        // between consecutive coin weights as coefficients), so it is
        // certainly positive iff all balances are >= 0 and some is
        // positive, certainly negative iff all are <= 0 and some is
        // negative, and undetermined otherwise.
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < n; i++) {
            int c = nextInt(in);
            int s = nextInt(in);
            update(1, 1, n, 1, c, s == 1 ? 1 : -1);
            char ans;
            if (mn[1] >= 0 && mx[1] > 0) ans = '>';
            else if (mx[1] <= 0 && mn[1] < 0) ans = '<';
            else ans = '?';
            out.append(ans).append('\n');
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
