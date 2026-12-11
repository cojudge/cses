import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Teleporters Path. Exit 0 = accepted. */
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
        int n = in.nextInt(), m = in.nextInt();
        HashMap<Long, Integer> id = new HashMap<>();
        for (int i = 0; i < m; i++) id.put((long) in.nextInt() * 200003L + in.nextInt(), i);
        String expected = ans.next(), got = out.next();
        boolean expImp = expected.equals("IMPOSSIBLE"), gotImp = got.equals("IMPOSSIBLE");
        if (expImp || gotImp) {
            if (expImp != gotImp) throw new Reject(expImp ? "expected IMPOSSIBLE" : "a valid journey exists");
            out.expectEnd();
            return;
        }
        long prev;
        try { prev = Long.parseLong(got); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(got) + "'"); }
        if (prev != 1) throw new Reject("journey must start at level 1");
        boolean[] used = new boolean[m];
        for (int i = 0; i < m; i++) {
            long v = out.nextLong();
            if (v < 1 || v > n) throw new Reject("level " + v + " out of range");
            Integer e = id.get(prev * 200003L + v);
            if (e == null) throw new Reject("no teleporter from " + prev + " to " + v);
            if (used[e]) throw new Reject("teleporter " + prev + " -> " + v + " used twice");
            used[e] = true;
            prev = v;
        }
        out.expectEnd();
        if (prev != n) throw new Reject("journey must end at level " + n);
    }
}
