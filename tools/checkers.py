#!/usr/bin/env python3
"""Write problems/<slug>/Checker.java for problems with several valid answers.

Contract (see Cojudge docs/design/STDIO_PROBLEMS.md): a Java program
(public class Main) run with input.txt (test input), output.txt (contestant
output) and answer.txt (reference output) in the working directory. Exit code
0 accepts; otherwise the printed message explains the rejection.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BASE = r'''import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: {title}. Exit 0 = accepted. */
public class Main {{
    static final class Tokens {{
        private final String[] t;
        private int i = 0;
        Tokens(String file) throws IOException {{
            String s = new String(Files.readAllBytes(Paths.get(file)));
            String trimmed = s.trim();
            t = trimmed.isEmpty() ? new String[0] : trimmed.split("\\s+");
        }}
        boolean hasNext() {{ return i < t.length; }}
        String next() {{
            if (i >= t.length) throw new Reject("output ended too early");
            return t[i++];
        }}
        long nextLong() {{
            String s = next();
            try {{ return Long.parseLong(s); }} catch (NumberFormatException e) {{ throw new Reject("expected an integer, got '" + abbrev(s) + "'"); }}
        }}
        int nextInt() {{ return (int) nextLong(); }}
        void expectEnd() {{ if (hasNext()) throw new Reject("extra output after the answer: '" + abbrev(t[i]) + "'"); }}
    }}

    static final class Reject extends RuntimeException {{
        Reject(String m) {{ super(m); }}
    }}

    static String abbrev(String s) {{ return s.length() > 40 ? s.substring(0, 40) + "..." : s; }}

    public static void main(String[] args) throws IOException {{
        Tokens in = new Tokens("input.txt"), out = new Tokens("output.txt"), ans = new Tokens("answer.txt");
        try {{
            check(in, out, ans);
        }} catch (Reject r) {{
            System.out.println("Wrong answer: " + r.getMessage());
            System.exit(1);
        }}
        System.out.println("ok");
    }}
{body}}}
'''

CHECKERS = {
    'permutations': ('Permutations', r'''
    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt();
        boolean possible = !ans.next().equals("NO");
        String first = out.next();
        if (first.equals("NO")) {
            if (!out.next().equals("SOLUTION")) throw new Reject("expected 'NO SOLUTION'");
            if (possible) throw new Reject("a beautiful permutation exists for n = " + n);
            out.expectEnd();
            return;
        }
        if (!possible) throw new Reject("no beautiful permutation exists for n = " + n + "; print NO SOLUTION");
        boolean[] seen = new boolean[n + 1];
        long prev = -1;
        for (int i = 0; i < n; i++) {
            long v = i == 0 ? parse(first) : out.nextLong();
            if (v < 1 || v > n) throw new Reject("value " + v + " is outside 1.." + n);
            if (seen[(int) v]) throw new Reject("value " + v + " appears twice");
            seen[(int) v] = true;
            if (prev != -1 && Math.abs(v - prev) == 1) throw new Reject("neighbours " + prev + " and " + v + " differ by 1");
            prev = v;
        }
        out.expectEnd();
    }
    static long parse(String s) {
        try { return Long.parseLong(s); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(s) + "'"); }
    }
'''),
    'two-sets': ('Two Sets', r'''
    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt();
        String expected = ans.next(), got = out.next();
        if (!got.equals("YES") && !got.equals("NO")) throw new Reject("expected YES or NO, got '" + abbrev(got) + "'");
        if (!got.equals(expected)) throw new Reject("answer should be " + expected);
        if (got.equals("NO")) { out.expectEnd(); return; }
        int[] owner = new int[n + 1];
        long[] sum = new long[3];
        int total = 0;
        for (int set = 1; set <= 2; set++) {
            long size = out.nextLong();
            if (size < 0 || size > n) throw new Reject("invalid size " + size + " for set " + set);
            for (long i = 0; i < size; i++) {
                long v = out.nextLong();
                if (v < 1 || v > n) throw new Reject("value " + v + " is outside 1.." + n);
                if (owner[(int) v] != 0) throw new Reject("value " + v + " is used more than once");
                owner[(int) v] = set;
                sum[set] += v;
                total++;
            }
        }
        out.expectEnd();
        if (total != n) throw new Reject("only " + total + " of the " + n + " numbers are used");
        if (sum[1] != sum[2]) throw new Reject("sums differ: " + sum[1] + " vs " + sum[2]);
    }
'''),
    'palindrome-reorder': ('Palindrome Reorder', r'''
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
'''),
    'gray-code': ('Gray Code', r'''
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
'''),
    'raab-game-i': ('Raab Game I', r'''
    static void check(Tokens in, Tokens out, Tokens ans) {
        int t = in.nextInt();
        for (int tc = 1; tc <= t; tc++) {
            int n = in.nextInt(), a = in.nextInt(), b = in.nextInt();
            String expected = ans.next();
            if (expected.equals("YES")) { for (int i = 0; i < 2 * n; i++) ans.next(); }
            String got = out.next();
            if (!got.equals("YES") && !got.equals("NO")) throw new Reject("test " + tc + ": expected YES or NO, got '" + abbrev(got) + "'");
            if (!got.equals(expected)) throw new Reject("test " + tc + " (n=" + n + ", a=" + a + ", b=" + b + "): answer should be " + expected);
            if (got.equals("NO")) continue;
            int[][] cards = new int[2][n];
            for (int p = 0; p < 2; p++) {
                boolean[] seen = new boolean[n + 1];
                for (int i = 0; i < n; i++) {
                    long v = out.nextLong();
                    if (v < 1 || v > n) throw new Reject("test " + tc + ": card " + v + " is outside 1.." + n);
                    if (seen[(int) v]) throw new Reject("test " + tc + ": player " + (p + 1) + " plays card " + v + " twice");
                    seen[(int) v] = true;
                    cards[p][i] = (int) v;
                }
            }
            int sa = 0, sb = 0;
            for (int i = 0; i < n; i++) {
                if (cards[0][i] > cards[1][i]) sa++;
                else if (cards[1][i] > cards[0][i]) sb++;
            }
            if (sa != a || sb != b) throw new Reject("test " + tc + ": the game ends " + sa + "-" + sb + ", expected " + a + "-" + b);
        }
        out.expectEnd();
    }
'''),
    'grid-coloring-i': ('Grid Coloring I', r'''
    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt(), m = in.nextInt();
        String[] orig = new String[n];
        for (int i = 0; i < n; i++) orig[i] = in.next();
        String first = out.next();
        if (first.equals("IMPOSSIBLE")) throw new Reject("a valid colouring always exists here");
        String[] g = new String[n];
        for (int i = 0; i < n; i++) {
            g[i] = i == 0 ? first : out.next();
            if (g[i].length() != m) throw new Reject("row " + (i + 1) + " has length " + g[i].length() + ", expected " + m);
        }
        out.expectEnd();
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                char ch = g[i].charAt(j);
                if (ch < 'A' || ch > 'D') throw new Reject("invalid letter '" + ch + "' at row " + (i + 1) + ", column " + (j + 1));
                if (ch == orig[i].charAt(j)) throw new Reject("cell at row " + (i + 1) + ", column " + (j + 1) + " keeps its letter " + ch);
                if (i > 0 && g[i - 1].charAt(j) == ch) throw new Reject("cells at rows " + i + "-" + (i + 1) + ", column " + (j + 1) + " share letter " + ch);
                if (j > 0 && g[i].charAt(j - 1) == ch) throw new Reject("cells at row " + (i + 1) + ", columns " + j + "-" + (j + 1) + " share letter " + ch);
            }
        }
    }
'''),
}


def main():
    for slug, (title, body) in CHECKERS.items():
        d = os.path.join(ROOT, 'problems', slug)
        assert os.path.isdir(d), slug
        with open(os.path.join(d, 'Checker.java'), 'w', newline='\n') as f:
            f.write(BASE.format(title=title, body=body))
    print(f'wrote {len(CHECKERS)} Checker.java files')


if __name__ == '__main__':
    main()
