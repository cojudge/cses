import java.io.*;
import java.util.*;

/** Reference solution: Knight's Tour (CSES 1689). Warnsdorff ordering with iterative backtracking. */
public class Main {
    static final int[] DR = {-2, -1, 1, 2, 2, 1, -1, -2}, DC = {1, 2, 2, 1, -1, -2, -2, -1};
    static int[][] board = new int[8][8];

    static boolean ok(int r, int c) { return r >= 0 && r < 8 && c >= 0 && c < 8 && board[r][c] == 0; }

    static int degree(int r, int c) {
        int d = 0;
        for (int k = 0; k < 8; k++) if (ok(r + DR[k], c + DC[k])) d++;
        return d;
    }

    public static void main(String[] args) throws IOException {
        Scanner sc = new Scanner(System.in);
        int x = sc.nextInt(), y = sc.nextInt();
        int[] rs = new int[65], cs = new int[65];
        int[][] order = new int[65][];  // candidate moves for each step, sorted by Warnsdorff degree
        int[] tried = new int[65];
        int step = 1;
        rs[1] = y - 1; cs[1] = x - 1;
        board[rs[1]][cs[1]] = 1;
        order[1] = candidates(rs[1], cs[1]);
        while (step < 64) {
            if (tried[step] < order[step].length) {
                int k = order[step][tried[step]++];
                int r = rs[step] + DR[k], c = cs[step] + DC[k];
                step++;
                rs[step] = r; cs[step] = c;
                board[r][c] = step;
                tried[step] = 0;
                order[step] = candidates(r, c);
            } else {
                board[rs[step]][cs[step]] = 0;
                step--;
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int r = 0; r < 8; r++) for (int c = 0; c < 8; c++) sb.append(board[r][c]).append(c == 7 ? '\n' : ' ');
        System.out.print(sb);
    }

    static int[] candidates(int r, int c) {
        Integer[] ks = new Integer[8];
        int cnt = 0;
        int[] deg = new int[8];
        for (int k = 0; k < 8; k++) if (ok(r + DR[k], c + DC[k])) { ks[cnt++] = k; deg[k] = degree(r + DR[k], c + DC[k]); }
        Integer[] arr = Arrays.copyOf(ks, cnt);
        Arrays.sort(arr, (a, b) -> deg[a] - deg[b]);
        int[] res = new int[cnt];
        for (int i = 0; i < cnt; i++) res[i] = arr[i];
        return res;
    }
}
