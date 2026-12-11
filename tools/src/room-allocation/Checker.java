import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Room Allocation. Exit 0 = accepted. */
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
        long[] a = new long[n], b = new long[n];
        for (int i = 0; i < n; i++) { a[i] = in.nextLong(); b[i] = in.nextLong(); }
        long best = ans.nextLong();
        long k = out.nextLong();
        if (k != best) throw new Reject("the number of rooms should be " + best + ", got " + k);
        int[] room = new int[n];
        for (int i = 0; i < n; i++) {
            long r = out.nextLong();
            if (r < 1 || r > k) throw new Reject("room " + r + " is outside 1.." + k);
            room[i] = (int) r;
        }
        out.expectEnd();
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        Arrays.sort(idx, (p, q) -> Long.compare(a[p], a[q]));
        long[] lastEnd = new long[(int) k + 1];       // 0 means the room is still unused (days start at 1)
        for (int t = 0; t < n; t++) {
            int i = idx[t];
            if (a[i] <= lastEnd[room[i]]) throw new Reject("customer " + (i + 1) + " overlaps another customer in room " + room[i]);
            lastEnd[room[i]] = Math.max(lastEnd[room[i]], b[i]);
        }
    }
}
