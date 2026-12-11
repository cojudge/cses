import java.io.*;
import java.util.*;

/** Reference solution: De Bruijn Sequence (CSES 1692). Iterative Hierholzer on (n-1)-bit nodes. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = new Scanner(System.in).nextInt();
        if (n == 1) { System.out.println("01"); return; }
        int nodes = 1 << (n - 1), mask = nodes - 1;
        int[] next = new int[nodes]; // next bit to try (0, 1, or 2 = exhausted)
        int[] stack = new int[(1 << n) + 2];
        int[] bitStack = new int[(1 << n) + 2];
        StringBuilder rev = new StringBuilder();
        int top = 0;
        stack[top] = 0; bitStack[top] = -1; top++;
        while (top > 0) {
            int v = stack[top - 1];
            if (next[v] < 2) {
                int b = next[v]++;
                stack[top] = ((v << 1) | b) & mask;
                bitStack[top] = b;
                top++;
            } else {
                top--;
                if (bitStack[top] >= 0) rev.append((char) ('0' + bitStack[top]));
            }
        }
        rev.reverse();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n - 1; i++) sb.append('0');
        sb.append(rev).append('\n');
        System.out.print(sb);
    }
}
