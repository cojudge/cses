import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Replace with Difference. Exit 0 = accepted. Simulates the
 *  operation sequence on a multiset; a -1 verdict is cross-checked
 *  against the reference classification. */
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
        String peekToken() { return hasNext() ? t[i] : null; }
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
        Map<Long, Integer> multiset = new HashMap<>();
        for (int i = 0; i < n; i++) {
            long v = in.nextLong();
            multiset.merge(v, 1, Integer::sum);
        }

        if (out.hasNext()) {
            String peek = out.peekToken();
            if ("-1".equals(peek)) {
                out.nextLong();
                out.expectEnd();
                if (!ans.hasNext() || ans.nextLong() != -1) {
                    throw new Reject("claimed -1 but a zero-reducing sequence exists");
                }
                return;
            }
        }

        for (int op = 0; op < n - 1; op++) {
            long a = out.nextLong();
            long b = out.nextLong();
            if (!take(multiset, a)) throw new Reject("value " + a + " not present at operation " + (op + 1));
            if (!take(multiset, b)) throw new Reject("value " + b + " not present at operation " + (op + 1));
            multiset.merge(Math.abs(a - b), 1, Integer::sum);
        }
        out.expectEnd();
        if (multiset.size() != 1 || !multiset.containsKey(0L)) {
            throw new Reject("final value is not 0: " + multiset);
        }
    }

    static boolean take(Map<Long, Integer> multiset, long v) {
        Integer count = multiset.get(v);
        if (count == null) return false;
        if (count == 1) multiset.remove(v);
        else multiset.put(v, count - 1);
        return true;
    }
}
