import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Palindrome Reorder. Exit 0 = accepted. */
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
        boolean possible = !ans.next().equals("NO");
        String got = out.next();
        if (got.equals("NO")) {
            if (!out.next().equals("SOLUTION")) throw new Reject("expected 'NO SOLUTION'");
            if (possible) throw new Reject("a palindrome can be formed");
            out.expectEnd();
            return;
        }
        if (!possible) throw new Reject("no palindrome can be formed; print NO SOLUTION");
        out.expectEnd();
        if (got.length() != s.length()) throw new Reject("length " + got.length() + " differs from input length " + s.length());
        int[] cnt = new int[128];
        for (int i = 0; i < s.length(); i++) cnt[s.charAt(i)]++;
        for (int i = 0; i < got.length(); i++) {
            char ch = got.charAt(i);
            if (ch >= 128 || --cnt[ch] < 0) throw new Reject("the output does not use the same letters as the input");
        }
        for (int i = 0, j = got.length() - 1; i < j; i++, j--) {
            if (got.charAt(i) != got.charAt(j)) throw new Reject("not a palindrome (positions " + (i + 1) + " and " + (j + 1) + ")");
        }
    }
}
