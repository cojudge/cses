import java.util.*;

/** Reference solution: Permutation Order (CSES 3397). Factorial number system with 64-bit ranks. */
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        long[] fact = new long[21];
        fact[0] = 1;
        for (int i = 1; i <= 20; i++) fact[i] = fact[i - 1] * i;
        int t = sc.nextInt();
        StringBuilder sb = new StringBuilder();
        while (t-- > 0) {
            int type = sc.nextInt(), n = sc.nextInt();
            boolean[] used = new boolean[n + 1];
            if (type == 1) {
                long k = sc.nextLong() - 1;
                for (int i = n; i >= 1; i--) {
                    long block = k / fact[i - 1];
                    k %= fact[i - 1];
                    int v = 0;
                    for (long c = -1; c < block; ) { v++; if (!used[v]) c++; }
                    used[v] = true;
                    sb.append(v).append(i == 1 ? '\n' : ' ');
                }
            } else {
                long k = 0;
                for (int i = 0; i < n; i++) {
                    int v = sc.nextInt(), smaller = 0;
                    for (int u = 1; u < v; u++) if (!used[u]) smaller++;
                    used[v] = true;
                    k += smaller * fact[n - 1 - i];
                }
                sb.append(k + 1).append('\n');
            }
        }
        System.out.print(sb);
    }
}
