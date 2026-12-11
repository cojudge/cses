import java.util.*;

/** Reference solution: Sliding Window Or (CSES 3405). Blocks of length k: suffix ors + running prefix or. */
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), k = sc.nextInt();
        long x = sc.nextLong(), a = sc.nextLong(), b = sc.nextLong(), c = sc.nextLong();
        int[] v = new int[n];
        for (int i = 0; i < n; i++) { v[i] = (int) x; x = (a * x + b) % c; }
        int[] suf = new int[n];
        for (int i = n - 1; i >= 0; i--) suf[i] = (i % k == k - 1 || i == n - 1) ? v[i] : v[i] | suf[i + 1];
        long ans = 0;
        int pre = 0; // or of the current block up to index e
        for (int e = 0; e < n; e++) {
            pre = (e % k == 0) ? v[e] : pre | v[e];
            int s = e - k + 1;
            if (s < 0) continue;
            // window [s, e]: if s starts a block, it is exactly that block's prefix up to e
            ans ^= (s % k == 0) ? pre : (suf[s] | pre);
        }
        System.out.println(ans);
    }
}
