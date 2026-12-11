import java.io.*;

/** Reference solution: Maximum Xor Subarray (CSES 1655). Binary trie over prefix xors. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        int maxNodes = (n + 1) * 30 + 2;
        int[] ch0 = new int[maxNodes], ch1 = new int[maxNodes];
        int nodes = 1; // node 0 is the root; child index 0 means "absent"
        int pref = 0, best = 0;
        // insert prefix 0
        for (int pass = 0; pass <= n; pass++) {
            if (pass > 0) {
                pref ^= nextInt();
                // query: maximise pref ^ stored
                int cur = 0, got = 0;
                for (int b = 29; b >= 0; b--) {
                    int bit = (pref >> b) & 1;
                    int want = bit == 1 ? ch0[cur] : ch1[cur];
                    if (want != 0) { got |= 1 << b; cur = want; }
                    else cur = bit == 1 ? ch1[cur] : ch0[cur];
                }
                if (got > best) best = got;
            }
            int cur = 0;
            for (int b = 29; b >= 0; b--) {
                if (((pref >> b) & 1) == 1) { if (ch1[cur] == 0) ch1[cur] = nodes++; cur = ch1[cur]; }
                else { if (ch0[cur] == 0) ch0[cur] = nodes++; cur = ch0[cur]; }
            }
        }
        System.out.println(best);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
