import java.io.*;
import java.util.*;

/** Reference solution: Planets Cycles (CSES 1751). Walk until a known/cyclic planet, fill answers backwards. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] t = new int[n + 1];
        for (int i = 1; i <= n; i++) t[i] = nextInt(in);
        int[] ans = new int[n + 1], stepOf = new int[n + 1], path = new int[n + 1];
        // stepOf[v] = (index on the current walk) + 1 while the walk is in progress
        for (int s = 1; s <= n; s++) {
            if (ans[s] != 0) continue;
            int len = 0, v = s;
            while (ans[v] == 0 && stepOf[v] == 0) { stepOf[v] = len + 1; path[len++] = v; v = t[v]; }
            int end = len;
            if (ans[v] == 0) {
                // closed a new cycle starting at index stepOf[v]-1
                int from = stepOf[v] - 1, cyc = len - from;
                for (int i = from; i < len; i++) ans[path[i]] = cyc;
                end = from;
            }
            for (int i = end - 1; i >= 0; i--) ans[path[i]] = ans[t[path[i]]] + 1;
            for (int i = 0; i < len; i++) stepOf[path[i]] = 0;
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= n; i++) sb.append(ans[i]).append(i == n ? '\n' : ' ');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
