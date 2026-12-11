import java.io.*;

/** Reference solution: Minimal Rotation (CSES 1110). Booth's algorithm. */
public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in), 1 << 16);
        String s = null;
        String line;
        while ((line = br.readLine()) != null) {
            line = line.trim();
            if (!line.isEmpty()) { s = line; break; }
        }
        if (s == null) return;
        int n = s.length();
        String t = s + s;

        // Booth: i and j are the two surviving candidate starts; k is how
        // far their rotations agree. A mismatch eliminates a whole block.
        int i = 0, j = 1, k = 0;
        while (i < n && j < n && k < n) {
            char a = t.charAt(i + k), b = t.charAt(j + k);
            if (a == b) {
                k++;
            } else if (a > b) {
                i = i + k + 1;
                if (i <= j) i = j + 1;
                k = 0;
            } else {
                j = j + k + 1;
                if (j <= i) j = i + 1;
                k = 0;
            }
        }
        int start = Math.min(i, j);
        System.out.print(t.substring(start, start + n) + "\n");
    }
}
