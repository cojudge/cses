import java.util.*;

/** Reference solution: Sliding Window Minimum (CSES 3221). Monotonic deque of (value, index). */
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), k = sc.nextInt();
        long x = sc.nextLong(), a = sc.nextLong(), b = sc.nextLong(), c = sc.nextLong();
        int[] dv = new int[n], di = new int[n];
        int head = 0, tail = 0;
        long ans = 0;
        for (int i = 0; i < n; i++) {
            int v = (int) x;
            while (tail > head && dv[tail - 1] >= v) tail--;
            dv[tail] = v; di[tail] = i; tail++;
            if (di[head] <= i - k) head++;
            if (i >= k - 1) ans ^= dv[head];
            x = (a * x + b) % c;
        }
        System.out.println(ans);
    }
}
