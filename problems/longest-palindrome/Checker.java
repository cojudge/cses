import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Longest Palindrome. Exit 0 = accepted. */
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
        String nextToken() { return next(); }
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
        String s = in.nextToken();
        String best = ans.nextToken();
        String cand = out.nextToken();
        out.expectEnd();
        if (cand.isEmpty()) throw new Reject("empty answer");
        if (cand.length() != best.length()) {
            throw new Reject("length " + cand.length() + " is not maximal (longest has length " + best.length() + ")");
        }
        for (int i = 0, j = cand.length() - 1; i < j; i++, j--) {
            if (cand.charAt(i) != cand.charAt(j)) throw new Reject("answer is not a palindrome");
        }
        if (!s.contains(cand)) throw new Reject("answer is not a substring of the input");
    }
}
