import java.io.*;
import java.util.*;

/** Reference solution: Mountain Range (CSES 3314). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] h = new int[n];
        for (int i = 0; i < n; i++) h[i] = nextInt(in);
        if (n == 0) {
            System.out.println(0);
            return;
        }

        // prevGe[i] / nextGe[i]: nearest index to the left / right with
        // height at least h[i], found with monotone stacks.
        int[] prevGe = new int[n];
        int[] nextGe = new int[n];
        ArrayDeque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!stack.isEmpty() && h[stack.peek()] < h[i]) stack.pop();
            prevGe[i] = stack.isEmpty() ? -1 : stack.peek();
            stack.push(i);
        }
        stack.clear();
        for (int i = n - 1; i >= 0; i--) {
            while (!stack.isEmpty() && h[stack.peek()] < h[i]) stack.pop();
            nextGe[i] = stack.isEmpty() ? -1 : stack.peek();
            stack.push(i);
        }

        // dp[i] = longest route ending at i. Only prevGe[i] and nextGe[i]
        // can glide directly to i, so process mountains tallest first.
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(h[b], h[a]));

        int[] dp = new int[n];
        int answer = 0;
        for (int i : order) {
            int best = 1;
            if (prevGe[i] != -1 && h[prevGe[i]] > h[i]) {
                best = Math.max(best, dp[prevGe[i]] + 1);
            }
            if (nextGe[i] != -1 && h[nextGe[i]] > h[i]) {
                best = Math.max(best, dp[nextGe[i]] + 1);
            }
            dp[i] = best;
            if (best > answer) answer = best;
        }
        System.out.println(answer);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
