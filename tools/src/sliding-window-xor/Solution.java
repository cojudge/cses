import java.util.*;

/** Reference solution: Sliding Window Xor (CSES 3426). Prefix xors kept in a ring buffer. */
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), k = sc.nextInt();
        long x = sc.nextLong(), a = sc.nextLong(), b = sc.nextLong(), c = sc.nextLong();
        int[] pref = new int[k + 1]; // pref[(i+1) % (k+1)] = xor of x[0..i]
        int cur = 0;
        long ans = 0;
        for (int i = 0; i < n; i++) {
            cur ^= (int) x;
            pref[(i + 1) % (k + 1)] = cur;
            if (i >= k - 1) ans ^= cur ^ pref[(i + 1 - k) % (k + 1)];
            x = (a * x + b) % c;
        }
        System.out.println(ans);
    }
}
