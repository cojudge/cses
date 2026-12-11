import java.io.*;

/** Reference solution: Bit Inversions (CSES 1188). */
public class Main {
    static int n;
    static int[] pref0, pref1, suff0, suff1, best0, best1;
    static boolean[] lazy;

    static void applyFlip(int node) {
        int t;
        t = pref0[node]; pref0[node] = pref1[node]; pref1[node] = t;
        t = suff0[node]; suff0[node] = suff1[node]; suff1[node] = t;
        t = best0[node]; best0[node] = best1[node]; best1[node] = t;
        lazy[node] = !lazy[node];
    }

    static void push(int node) {
        if (lazy[node]) {
            applyFlip(node * 2);
            applyFlip(node * 2 + 1);
            lazy[node] = false;
        }
    }

    static void pull(int node, int l, int r) {
        int mid = (l + r) / 2;
        int leftLen = mid - l + 1;
        int rightLen = r - mid;
        int left = node * 2, right = left + 1;
        pref0[node] = (pref0[left] == leftLen) ? leftLen + pref0[right] : pref0[left];
        pref1[node] = (pref1[left] == leftLen) ? leftLen + pref1[right] : pref1[left];
        suff0[node] = (suff0[right] == rightLen) ? rightLen + suff0[left] : suff0[right];
        suff1[node] = (suff1[right] == rightLen) ? rightLen + suff1[left] : suff1[right];
        best0[node] = Math.max(Math.max(best0[left], best0[right]), suff0[left] + pref0[right]);
        best1[node] = Math.max(Math.max(best1[left], best1[right]), suff1[left] + pref1[right]);
    }

    static void build(int node, int l, int r, byte[] bits) {
        if (l == r) {
            int b = bits[l];
            pref0[node] = suff0[node] = best0[node] = (b == 0) ? 1 : 0;
            pref1[node] = suff1[node] = best1[node] = (b == 1) ? 1 : 0;
            return;
        }
        int mid = (l + r) / 2;
        build(node * 2, l, mid, bits);
        build(node * 2 + 1, mid + 1, r, bits);
        pull(node, l, r);
    }

    static void update(int node, int l, int r, int pos) {
        if (l == r) {
            applyFlip(node);
            lazy[node] = false;
            return;
        }
        push(node);
        int mid = (l + r) / 2;
        if (pos <= mid) update(node * 2, l, mid, pos);
        else update(node * 2 + 1, mid + 1, r, pos);
        pull(node, l, r);
    }

    public static void main(String[] args) throws IOException {
        String content = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        String[] parts = content.split("\\s+");
        String bitsStr = parts[0];
        n = bitsStr.length();
        byte[] bits = new byte[n];
        for (int i = 0; i < n; i++) bits[i] = (byte) (bitsStr.charAt(i) - '0');
        int m = Integer.parseInt(parts[1]);

        int size = 4 * Math.max(1, n) + 5;
        pref0 = new int[size];
        pref1 = new int[size];
        suff0 = new int[size];
        suff1 = new int[size];
        best0 = new int[size];
        best1 = new int[size];
        lazy = new boolean[size];
        if (n > 0) build(1, 0, n - 1, bits);

        StringBuilder out = new StringBuilder();
        for (int i = 0; i < m; i++) {
            int x = Integer.parseInt(parts[2 + i]);
            update(1, 0, n - 1, x - 1);
            if (i > 0) out.append(' ');
            out.append(Math.max(best0[1], best1[1]));
        }
        System.out.println(out);
    }
}
