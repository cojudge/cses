import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Same Sum Subsets. Exit 0 = accepted. */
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
        long[] x = new long[n];
        long sum = 0;
        for (int i = 0; i < n; i++) {
            x[i] = in.nextLong();
            sum += x[i];
        }

        String first = out.next();
        if (first.equals("IMPOSSIBLE")) {
            // Under sum <= 2^n - 2 a solution always exists.
            if (n < 63 && sum <= (1L << n) - 2) {
                throw new Reject("a solution always exists under the constraints, but IMPOSSIBLE was printed");
            }
            out.expectEnd();
            return;
        }

        // Multiset of unused indices per value.
        HashMap<Long, ArrayDeque<Integer>> byValue = new HashMap<>();
        for (int i = 0; i < n; i++) {
            byValue.computeIfAbsent(x[i], k -> new ArrayDeque<>()).add(i);
        }
        boolean[] used = new boolean[n];

        long[] sums = new long[2];
        for (int s = 0; s < 2; s++) {
            int cnt;
            try {
                cnt = (s == 0) ? Integer.parseInt(first) : out.nextInt();
            } catch (NumberFormatException e) {
                throw new Reject("expected subset size, got '" + abbrev(first) + "'");
            }
            if (cnt < 1 || cnt > n) throw new Reject("subset size must be positive, got " + cnt);
            long subsetSum = 0;
            for (int k = 0; k < cnt; k++) {
                long v = out.nextLong();
                ArrayDeque<Integer> avail = byValue.get(v);
                if (avail == null || avail.isEmpty()) {
                    throw new Reject("value " + v + " is not available (not in the set or used twice)");
                }
                int idx = avail.poll();
                used[idx] = true;
                subsetSum += v;
            }
            sums[s] = subsetSum;
        }
        out.expectEnd();
        if (sums[0] != sums[1]) {
            throw new Reject("subset sums differ: " + sums[0] + " vs " + sums[1]);
        }
        if (sums[0] == 0) throw new Reject("subset sum must be positive");
    }
}
