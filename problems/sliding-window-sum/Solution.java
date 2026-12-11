import java.util.*;

/** Reference solution: Sliding Window Sum (CSES 3220). Ring buffer of the last k values + running sum. */
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), k = sc.nextInt();
        long x = sc.nextLong(), a = sc.nextLong(), b = sc.nextLong(), c = sc.nextLong();
        int[] ring = new int[k];
        long sum = 0, ans = 0;
        for (int i = 0; i < n; i++) {
            int v = (int) x;
            if (i >= k) sum -= ring[i % k];
            ring[i % k] = v;
            sum += v;
            if (i >= k - 1) ans ^= sum;
            x = (a * x + b) % c;
        }
        System.out.println(ans);
    }
}
