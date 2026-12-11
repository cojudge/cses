import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Beautiful Permutation II. Exit 0 = accepted. */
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
        List<String> allRemaining() {
            List<String> result = new ArrayList<>();
            while (hasNext()) result.add(next());
            return result;
        }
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
        List<String> expected = ans.allRemaining();
        List<String> got = out.allRemaining();

        boolean noSolution = !expected.isEmpty() && expected.get(0).equals("NO");
        if (noSolution) {
            // No beautiful permutation exists exactly for n = 2 and n = 3.
            if (n != 2 && n != 3) throw new Reject("reference claims no solution for n=" + n);
            if (got.size() != 2 || !got.get(0).equals("NO") || !got.get(1).equals("SOLUTION")) {
                throw new Reject("expected NO SOLUTION");
            }
            return;
        }

        // The lexicographically smallest beautiful permutation is
        // unique, so the output must equal the reference permutation.
        if (got.size() != n) throw new Reject("expected " + n + " numbers, got " + got.size());
        if (expected.size() != n) throw new Reject("reference answer malformed");
        boolean[] seen = new boolean[n + 1];
        int prev = -1000000000;
        for (int i = 0; i < n; i++) {
            long v;
            long e;
            try { v = Long.parseLong(got.get(i)); } catch (NumberFormatException ex) { throw new Reject("expected an integer, got '" + abbrev(got.get(i)) + "'"); }
            try { e = Long.parseLong(expected.get(i)); } catch (NumberFormatException ex) { throw new Reject("reference malformed"); }
            if (v < 1 || v > n) throw new Reject("value out of range 1.." + n + ": " + v);
            if (seen[(int) v]) throw new Reject("value repeated: " + v);
            seen[(int) v] = true;
            if (i > 0 && Math.abs(v - prev) == 1) throw new Reject("adjacent elements differ by 1 at position " + (i + 1));
            if (v != e) throw new Reject("not the lexicographically smallest beautiful permutation at position " + (i + 1));
            prev = (int) v;
        }
    }
}
