import java.io.*;

/** Reference solution: Maximum Building I (CSES 1147). */
public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String first = br.readLine();
        while (first != null && first.trim().isEmpty()) first = br.readLine();
        String[] parts = first.trim().split("\\s+");
        int n = Integer.parseInt(parts[0]);
        int m = Integer.parseInt(parts[1]);

        int[] heights = new int[m];
        int[] stack = new int[m + 1];
        long best = 0;
        for (int i = 0; i < n; i++) {
            String row = br.readLine();
            while (row != null && row.length() < m) row += br.readLine();
            for (int j = 0; j < m; j++) {
                heights[j] = (row.charAt(j) == '.') ? heights[j] + 1 : 0;
            }
            // Largest rectangle in the histogram of this row, with a
            // zero-height sentinel column at the end.
            int top = 0;
            for (int j = 0; j <= m; j++) {
                int cur = (j == m) ? 0 : heights[j];
                while (top > 0 && heights[stack[top - 1]] > cur) {
                    int height = heights[stack[--top]];
                    int left = (top > 0) ? stack[top - 1] : -1;
                    long area = (long) height * (j - left - 1);
                    if (area > best) best = area;
                }
                if (j < m) stack[top++] = j;
            }
        }
        System.out.println(best);
    }
}
