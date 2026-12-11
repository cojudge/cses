import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Gray Code. Exit 0 = accepted. */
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
        int total = 1 << n;
        boolean[] seen = new boolean[total];
        int prev = -1;
        for (int i = 0; i < total; i++) {
            String s = out.next();
            if (s.length() != n) throw new Reject("line " + (i + 1) + " has length " + s.length() + ", expected " + n);
            int v = 0;
            for (int k = 0; k < n; k++) {
                char ch = s.charAt(k);
                if (ch != '0' && ch != '1') throw new Reject("line " + (i + 1) + " is not a bit string");
                v = v * 2 + (ch - '0');
            }
            if (seen[v]) throw new Reject("bit string " + s + " appears twice");
            seen[v] = true;
            if (prev != -1 && Integer.bitCount(prev ^ v) != 1) throw new Reject("lines " + i + " and " + (i + 1) + " differ in more than one bit");
            prev = v;
        }
        out.expectEnd();
    }
}
