import java.io.*;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.PriorityQueue;

/** Reference solution: Programmers and Artists (CSES 2426). */
public class Main {
    static final class Person {
        long x, y;
        Person(long x, long y) {
            this.x = x;
            this.y = y;
        }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int a = nextInt(in);
        int b = nextInt(in);
        int n = nextInt(in);
        List<Person> people = new ArrayList<>(n);
        for (int i = 0; i < n; i++) {
            people.add(new Person(nextLong(in), nextLong(in)));
        }

        // Sort by decreasing (x - y): programmers should be chosen
        // from the left part and artists from the right part. For
        // every split, the best a programmers on the left and the
        // best b artists on the right are maintained with two heaps
        // (top sums), and the maximum total is the answer.
        people.sort(Comparator.comparingLong((Person p) -> p.x - p.y).reversed());

        long[] prefProg = new long[n + 1];
        prefProg[0] = (a == 0) ? 0 : Long.MIN_VALUE / 4;
        {
            PriorityQueue<Long> heap = new PriorityQueue<>();
            long sum = 0;
            for (int i = 0; i < n; i++) {
                heap.add(people.get(i).x);
                sum += people.get(i).x;
                if (heap.size() > a) sum -= heap.poll();
                prefProg[i + 1] = (heap.size() == a) ? sum : Long.MIN_VALUE / 4;
            }
        }
        long[] suffArt = new long[n + 2];
        {
            PriorityQueue<Long> heap = new PriorityQueue<>();
            long sum = 0;
            suffArt[n] = (b == 0) ? 0 : Long.MIN_VALUE / 4;
            for (int i = n - 1; i >= 0; i--) {
                heap.add(people.get(i).y);
                sum += people.get(i).y;
                if (heap.size() > b) sum -= heap.poll();
                suffArt[i] = (heap.size() == b) ? sum : Long.MIN_VALUE / 4;
            }
        }

        long answer = Long.MIN_VALUE / 4;
        for (int split = 0; split <= n; split++) {
            if (prefProg[split] < 0 || suffArt[split] < 0) continue;
            answer = Math.max(answer, prefProg[split] + suffArt[split]);
        }
        System.out.println(answer);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int bb = in.read();
        while (bb < '0' || bb > '9') {
            if (bb < 0) return r;
            bb = in.read();
        }
        while (bb >= '0' && bb <= '9') { r = r * 10 + (bb - '0'); bb = in.read(); }
        return r;
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
