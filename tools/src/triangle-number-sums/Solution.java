import java.util.*;

/** Reference solution: Triangle Number Sums (CSES 3406). Direct search over the larger triangle number. */
public class Main {
    static boolean isTriangle(long v) { // v = k(k+1)/2 with k >= 1  <=>  8v+1 is an odd perfect square
        if (v <= 0) return false;
        long s = (long) Math.sqrt(8.0 * v + 1);
        while (s * s > 8 * v + 1) s--;
        while ((s + 1) * (s + 1) <= 8 * v + 1) s++;
        return s * s == 8 * v + 1;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int t = sc.nextInt();
        StringBuilder sb = new StringBuilder();
        while (t-- > 0) {
            long n = sc.nextLong();
            int ans = 3; // Gauss: three always suffice
            if (isTriangle(n)) ans = 1;
            else {
                for (long k = 1; k * (k + 1) / 2 < n; k++) {
                    long tk = k * (k + 1) / 2;
                    if (isTriangle(n - tk)) { ans = 2; break; }
                }
            }
            sb.append(ans).append('\n');
        }
        System.out.print(sb);
    }
}
