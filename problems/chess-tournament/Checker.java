import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Chess Tournament. Exit 0 = accepted. */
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

    // Havel-Hakimi decision procedure: is the degree sequence graphic?
    static boolean isGraphic(int[] x) {
        int n = x.length - 1;
        long sum = 0;
        PriorityQueue<int[]> heap = new PriorityQueue<>((p, q) -> p[0] != q[0]
                ? Integer.compare(q[0], p[0]) : Integer.compare(p[1], q[1]));
        for (int i = 1; i <= n; i++) {
            if (x[i] < 0 || x[i] > n - 1) return false;
            sum += x[i];
            if (x[i] > 0) heap.offer(new int[] {x[i], i});
        }
        if ((sum & 1L) != 0) return false;
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int need = top[0];
            if (need > heap.size()) return false;
            List<int[]> partners = new ArrayList<>();
            for (int i = 0; i < need; i++) {
                int[] partner = heap.poll();
                if (--partner[0] > 0) partners.add(partner);
            }
            heap.addAll(partners);
        }
        return true;
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt();
        int[] x = new int[n + 1];
        for (int i = 1; i <= n; i++) x[i] = in.nextInt();

        String first = out.next();
        if (first.equals("IMPOSSIBLE")) {
            if (isGraphic(x)) throw new Reject("IMPOSSIBLE claimed, but a schedule exists");
            out.expectEnd();
            return;
        }
        long k;
        try { k = Long.parseLong(first); } catch (NumberFormatException e) { throw new Reject("expected the number of games or IMPOSSIBLE, got '" + abbrev(first) + "'"); }
        if (k < 0 || k > 1000000000L) throw new Reject("game count out of range: " + k);

        int[] remaining = x.clone();
        HashSet<Long> played = new HashSet<>();
        for (long e = 0; e < k; e++) {
            int u = out.nextInt();
            int v = out.nextInt();
            if (u < 1 || u > n || v < 1 || v > n) throw new Reject("player number out of range: " + u + " " + v);
            if (u == v) throw new Reject("player cannot play against themselves: " + u);
            int lo = Math.min(u, v), hi = Math.max(u, v);
            long key = ((long) lo << 32) | (hi & 0xffffffffL);
            if (!played.add(key)) throw new Reject("pair plays more than once: " + lo + " " + hi);
            if (--remaining[u] < 0) throw new Reject("player " + u + " plays more games than requested");
            if (--remaining[v] < 0) throw new Reject("player " + v + " plays more games than requested");
        }
        out.expectEnd();
        for (int i = 1; i <= n; i++) {
            if (remaining[i] != 0) throw new Reject("player " + i + " still wants " + remaining[i] + " more games");
        }
    }
}
