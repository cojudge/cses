import java.io.*;
import java.util.*;

/** Reference solution: Letter Pair Move Game (CSES 2427). Prefix fixing on (seq, gap). */
public class Main {
    static final class Solver {
        int L;
        ArrayList<Character> seq = new ArrayList<>();
        int g;
        ArrayList<String> out = new ArrayList<>();

        String boxString() {
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < g; i++) sb.append(seq.get(i));
            sb.append("..");
            for (int i = g; i < L; i++) sb.append(seq.get(i));
            return sb.toString();
        }

        ArrayList<Character> applyAbstract(ArrayList<Character> cs, int cg, int i, int[] ngOut) {
            ArrayList<Character> rest = new ArrayList<>();
            for (int k = 0; k < L; k++) {
                if (k != i && k != i + 1) rest.add(cs.get(k));
            }
            int ins = i < cg ? cg - 2 : cg;
            ArrayList<Character> ns = new ArrayList<>();
            ns.addAll(rest.subList(0, ins));
            ns.add(cs.get(i));
            ns.add(cs.get(i + 1));
            ns.addAll(rest.subList(ins, rest.size()));
            ngOut[0] = i >= cg ? i + 2 : i;
            return ns;
        }

        void applyMove(int i) {
            int[] ng = new int[1];
            seq = applyAbstract(seq, g, i, ng);
            g = ng[0];
            out.add(boxString());
        }

        boolean legal(int i) {
            return i >= 0 && i <= L - 2 && i != g - 1;
        }

        void walkTo(int target) {
            while (g < target) applyMove(g);
            while (g > target) applyMove(g - 2);
        }

        void flipParity(int p) {
            for (int iter = 0; iter < 10000; iter++) {
                if (((g - p) & 1) == 0) return;
                if (g < p) {
                    applyMove(g);
                    continue;
                }
                if (p + 2 <= L - 2 && p + 2 != g - 1) {
                    applyMove(p + 2);
                    continue;
                }
                if (p != g - 1) {
                    applyMove(p);
                    continue;
                }
                applyMove(g);
            }
        }

        static final class AbsState {
            final ArrayList<Character> seq;
            final int g;
            final String key;

            AbsState(ArrayList<Character> seq, int g) {
                this.seq = seq;
                this.g = g;
                StringBuilder sb = new StringBuilder();
                for (char c : seq) sb.append(c);
                sb.append('|').append(g);
                this.key = sb.toString();
            }
        }

        boolean bfsSolve(int p, boolean restrict) {
            ArrayList<Character> tgt = new ArrayList<>(seq);
            Collections.sort(tgt);
            AbsState start = new AbsState(new ArrayList<>(seq), g);
            HashMap<String, AbsState> parentState = new HashMap<>();
            HashMap<String, Integer> parentMove = new HashMap<>();
            ArrayDeque<AbsState> dq = new ArrayDeque<>();
            parentState.put(start.key, start);
            parentMove.put(start.key, -1);
            dq.add(start);
            AbsState goal = null;
            while (!dq.isEmpty()) {
                AbsState cur = dq.poll();
                if (cur.seq.equals(tgt)) {
                    goal = cur;
                    break;
                }
                for (int i = 0; i + 1 < L; i++) {
                    if (i == cur.g - 1) continue;
                    if (restrict && i < p - 2) continue;
                    int[] ng = new int[1];
                    ArrayList<Character> ns = applyAbstract(cur.seq, cur.g, i, ng);
                    AbsState nxt = new AbsState(ns, ng[0]);
                    if (!parentState.containsKey(nxt.key)) {
                        parentState.put(nxt.key, cur);
                        parentMove.put(nxt.key, i);
                        dq.add(nxt);
                    }
                }
            }
            if (goal == null) return false;
            ArrayList<Integer> path = new ArrayList<>();
            AbsState cur = goal;
            while (parentMove.get(cur.key) != -1) {
                path.add(parentMove.get(cur.key));
                cur = parentState.get(cur.key);
            }
            for (int idx = path.size() - 1; idx >= 0; idx--) applyMove(path.get(idx));
            return true;
        }

        boolean solve() {
            ArrayList<Character> tgt = new ArrayList<>(seq);
            Collections.sort(tgt);
            if (seq.equals(tgt)) return true;
            int n = L / 2 + 1;
            if (n <= 3) return bfsSolve(0, false);
            int p = 0;
            long guard = 0;
            while (p < L) {
                if (++guard > 200000) return false;
                if (seq.get(p).equals(tgt.get(p))) {
                    p++;
                    continue;
                }
                if (L - p <= 10) {
                    return bfsSolve(p, true);
                }
                int q = findOcc(p, tgt);
                if (q == -1) {
                    if (((g - p) & 1) != 0) flipParity(p);
                    walkTo(p);
                    applyMove(L - 2);
                    continue;
                }
                if (((g - p) & 1) != 0) flipParity(p);
                walkTo(p);
                q = findOcc(p, tgt);
                if (q == -1) {
                    applyMove(L - 2);
                    continue;
                }
                applyMove(q);
            }
            return seq.equals(tgt);
        }

        int findOcc(int p, ArrayList<Character> tgt) {
            for (int qq = p; qq <= L - 2; qq++) {
                if (seq.get(qq).equals(tgt.get(p))) return qq;
            }
            return -1;
        }

        boolean solveWithOcc() {
            return solve();
        }
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        String s = in.nextToken();
        Solver solver = new Solver();
        solver.L = 2 * n - 2;
        solver.g = s.indexOf('.');
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c != '.') solver.seq.add(c);
        }
        // findOcc needs the current p; handled inside solve via helper below.
        boolean ok = solver.solveWithOcc();
        StringBuilder sb = new StringBuilder();
        if (!ok) {
            sb.append("-1\n");
        } else {
            sb.append(solver.out.size()).append('\n');
            for (String line : solver.out) sb.append(line).append('\n');
        }
        System.out.print(sb);
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        String nextToken() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && c <= ' ');
            if (c == -1) return "";
            StringBuilder sb = new StringBuilder();
            while (c != -1 && c > ' ') {
                sb.append((char) c);
                c = in.read();
            }
            return sb.toString();
        }

        int nextInt() throws IOException {
            return Integer.parseInt(nextToken());
        }
    }
}
