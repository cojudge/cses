import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Giant Pizza. Exit 0 = accepted. */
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
        String[] s1 = new String[n], s2 = new String[n];
        int[] x1 = new int[n], x2 = new int[n];
        for (int i = 0; i < n; i++) { s1[i] = in.next(); x1[i] = in.nextInt(); s2[i] = in.next(); x2[i] = in.nextInt(); }
        String expected = ans.next(), got = out.next();
        boolean expImp = expected.equals("IMPOSSIBLE"), gotImp = got.equals("IMPOSSIBLE");
        if (expImp || gotImp) {
            if (expImp != gotImp) throw new Reject(expImp ? "expected IMPOSSIBLE" : "a valid pizza exists");
            out.expectEnd();
            return;
        }
        // accept "+ - +" (one token per topping) or "+-+" (a single token)
        StringBuilder sb = new StringBuilder(got);
        while (out.hasNext()) sb.append(out.next());
        String s = sb.toString();
        if (s.length() != m) throw new Reject("expected " + m + " symbols, got " + s.length());
        for (int i = 0; i < m; i++) if (s.charAt(i) != '+' && s.charAt(i) != '-') throw new Reject("invalid symbol '" + s.charAt(i) + "'");
        for (int i = 0; i < n; i++) {
            boolean ok1 = (s.charAt(x1[i] - 1) == '+') == s1[i].equals("+");
            boolean ok2 = (s.charAt(x2[i] - 1) == '+') == s2[i].equals("+");
            if (!ok1 && !ok2) throw new Reject("family member " + (i + 1) + " has no wish fulfilled");
        }
    }
}
