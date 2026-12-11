import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Shortest Subsequence. Exit 0 = accepted. */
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

    static int codeOf(char ch) {
        switch (ch) {
            case 'A': return 0;
            case 'C': return 1;
            case 'G': return 2;
            case 'T': return 3;
            default: return -1;
        }
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        String s = in.next();

        // Shortest absent-subsequence length: repeatedly take the
        // shortest segment containing all four letters (the greedy
        // farthest-next-occurrence rounds); one more character is
        // needed in the final partial segment.
        int rounds = 0;
        int pos = 0;
        int n = s.length();
        while (pos < n) {
            boolean[] seen = new boolean[4];
            int seenCount = 0;
            while (pos < n && seenCount < 4) {
                int c = codeOf(s.charAt(pos++));
                if (c >= 0 && !seen[c]) {
                    seen[c] = true;
                    seenCount++;
                }
            }
            if (seenCount < 4) break;
            rounds++;
        }
        int shortest = rounds + 1;

        String answer = out.next();
        out.expectEnd();
        if (answer.isEmpty()) throw new Reject("empty answer");
        for (int i = 0; i < answer.length(); i++) {
            if (codeOf(answer.charAt(i)) < 0) throw new Reject("character outside ACGT: '" + answer.charAt(i) + "'");
        }
        if (answer.length() != shortest) {
            throw new Reject("length " + answer.length() + " is not the shortest possible " + shortest);
        }
        // The answer must not be a subsequence of s.
        int p = 0;
        for (int i = 0; i < answer.length(); i++) {
            char need = answer.charAt(i);
            while (p < n && s.charAt(p) != need) p++;
            if (p >= n) return;
            p++;
        }
        throw new Reject("answer is a subsequence of the given sequence");
    }
}
