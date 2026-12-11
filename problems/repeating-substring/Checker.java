import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Repeating Substring. Exit 0 = accepted. */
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
        String s = in.next();
        String expected = ans.next(), got = out.next();
        out.expectEnd();
        if (expected.equals("-1") || got.equals("-1")) {
            if (!got.equals(expected)) throw new Reject(expected.equals("-1") ? "no substring repeats" : "a repeating substring exists");
            return;
        }
        if (got.length() != expected.length()) throw new Reject("length " + got.length() + " is not the maximum " + expected.length());
        int first = s.indexOf(got);
        if (first < 0) throw new Reject("'" + abbrev(got) + "' does not occur in the string");
        if (s.indexOf(got, first + 1) < 0) throw new Reject("'" + abbrev(got) + "' occurs only once");
    }
}
