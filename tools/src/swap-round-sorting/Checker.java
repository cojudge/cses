import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Swap Round Sorting. Exit 0 = accepted. Simulates the rounds
 *  (verifying disjointness within each round) and checks the array ends
 *  sorted and the round count equals the optimum (0/1/2 by cycle length). */
public class Main {
    static final class Tokens {
        private final String[] t;
        private int i = 0;
        Tokens(String file) throws IOException {
            String s = new String(Files.readAllBytes(Paths.get(file)));
            String trimmed = s.trim();
            t = trimmed.isEmpty() ? new String[0] : trimmed.split("\\s+");
        }
        boolean hasNext() { return i < t.length; }
        String next() {
            if (i >= t.length) throw new Reject("output ended too early");
            return t[i++];
        }
        long nextLong() {
            String s = next();
            try { return Long.parseLong(s); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(s) + "'"); }
        }
        int nextInt() { return (int) nextLong(); }
        void expectEnd() { if (hasNext()) throw new Reject("extra output after the answer: '" + abbrev(t[i]) + "'"); }
    }

    static final class Reject extends RuntimeException {
        Reject(String m) { super(m); }
    }

    static String abbrev(String s) { return s.length() > 40 ? s.substring(0, 40) + "..." : s; }

    public static void main(String[] args) throws IOException {
        Tokens in = new Tokens("input.txt"), out = new Tokens("output.txt"), ans = new Tokens("answer.txt");
        try {
            check(in, out, ans);
        } catch (Reject r) {
            System.out.println("Wrong answer: " + r.getMessage());
            System.exit(1);
        }
        System.out.println("ok");
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt();
        int[] arr = new int[n + 1];
        for (int i = 1; i <= n; i++) arr[i] = in.nextInt();

        // Optimum: 0 if sorted, 1 if every cycle has length at most 2,
        // else 2.
        boolean[] seen = new boolean[n + 1];
        int maxCycle = 0;
        boolean identity = true;
        for (int i = 1; i <= n; i++) {
            if (arr[i] != i) identity = false;
            if (seen[i]) continue;
            int len = 0;
            for (int cur = i; !seen[cur]; cur = arr[cur]) {
                seen[cur] = true;
                len++;
            }
            maxCycle = Math.max(maxCycle, len);
        }
        long optimum = identity ? 0 : (maxCycle <= 2 ? 1 : 2);

        long k = out.nextLong();
        if (k != optimum) {
            throw new Reject("expected the minimum " + optimum + " rounds, got " + k);
        }
        boolean[] used = new boolean[n + 1];
        for (long round = 0; round < k; round++) {
            long swaps = out.nextLong();
            if (swaps < 0) throw new Reject("negative swap count");
            Arrays.fill(used, false);
            for (long s = 0; s < swaps; s++) {
                long a = out.nextLong(), b = out.nextLong();
                if (a < 1 || a > n || b < 1 || b > n || a == b) {
                    throw new Reject("bad swap " + a + " " + b + " in round " + (round + 1));
                }
                if (used[(int) a] || used[(int) b]) {
                    throw new Reject("positions reused within round " + (round + 1));
                }
                used[(int) a] = used[(int) b] = true;
                int tmp = arr[(int) a];
                arr[(int) a] = arr[(int) b];
                arr[(int) b] = tmp;
            }
        }
        out.expectEnd();
        for (int i = 1; i <= n; i++) {
            if (arr[i] != i) throw new Reject("array not sorted after the rounds");
        }
    }
}
