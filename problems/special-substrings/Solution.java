import java.io.*;
import java.util.HashMap;
import java.util.Map;

/** Reference solution: Special Substrings (CSES 2186). */
public class Main {
    static long splitmix64(long[] state) {
        state[0] += 0x9e3779b97f4a7c15L;
        long z = state[0];
        z = (z ^ (z >>> 30)) * 0xbf58476d1ce4e5b9L;
        z = (z ^ (z >>> 27)) * 0x94d049bb133111ebL;
        return z ^ (z >>> 31);
    }

    public static void main(String[] args) throws IOException {
        String s = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        if (!s.isEmpty()) s = s.split("\\s+")[0];
        int n = s.length();

        boolean[] present = new boolean[26];
        for (int i = 0; i < n; i++) {
            char ch = s.charAt(i);
            if (ch >= 'a' && ch <= 'z') present[ch - 'a'] = true;
        }
        int distinct = 0;
        int ref = -1;
        for (int c = 0; c < 26; c++) {
            if (present[c]) {
                distinct++;
                ref = c;
            }
        }
        if (distinct == 0) {
            System.out.println(0);
            return;
        }

        long[] coeff = new long[26];
        long[] state = {0x243f6a8885a308d3L};
        for (int c = 0; c < 26; c++) coeff[c] = splitmix64(state);
        long coeffSum = 0;
        for (int c = 0; c < 26; c++) {
            if (present[c] && c != ref) coeffSum += coeff[c];
        }

        // Hash of the prefix difference vector (counts relative to the
        // reference character), maintained in O(1) per character:
        // a non-reference letter adds its coefficient, the reference
        // letter subtracts the sum of all coefficients. Two prefixes
        // give a special substring exactly when their hashes and
        // their indices modulo `distinct` agree (the length condition
        // then forces all counts to be equal and positive).
        Map<Long, Long> counts = new HashMap<>();
        long hash = 0;
        counts.put(combine(hash, 0), 1L);
        long answer = 0;
        for (int i = 1; i <= n; i++) {
            char ch = s.charAt(i - 1);
            int c = ch - 'a';
            if (c < 0 || c >= 26 || !present[c]) continue;
            if (c == ref) hash -= coeffSum;
            else hash += coeff[c];
            long key = combine(hash, i % distinct);
            long prev = counts.getOrDefault(key, 0L);
            answer += prev;
            counts.put(key, prev + 1);
        }
        System.out.println(answer);
    }

    static long combine(long hash, int modValue) {
        return hash ^ (modValue * 0x9e3779b97f4a7c15L);
    }
}
