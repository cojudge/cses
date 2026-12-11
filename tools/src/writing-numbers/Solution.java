import java.io.*;
import java.math.BigInteger;

/** Reference solution: Writing Numbers (CSES 1086). */
public class Main {
    static BigInteger countDigit(BigInteger m, int d) {
        if (m.signum() <= 0) return BigInteger.ZERO;
        BigInteger count = BigInteger.ZERO;
        BigInteger factor = BigInteger.ONE;
        BigInteger ten = BigInteger.TEN;
        while (factor.compareTo(m) <= 0) {
            BigInteger higher = m.divide(factor.multiply(ten));
            int cur = m.divide(factor).mod(ten).intValue();
            BigInteger lower = m.mod(factor);
            if (d == 0) {
                if (higher.signum() > 0) {
                    if (cur == 0) {
                        count = count.add(higher.subtract(BigInteger.ONE)
                                .multiply(factor)).add(lower).add(BigInteger.ONE);
                    } else {
                        count = count.add(higher.multiply(factor));
                    }
                }
            } else {
                if (cur > d) {
                    count = count.add(higher.add(BigInteger.ONE).multiply(factor));
                } else if (cur == d) {
                    count = count.add(higher.multiply(factor)).add(lower).add(BigInteger.ONE);
                } else {
                    count = count.add(higher.multiply(factor));
                }
            }
            factor = factor.multiply(ten);
        }
        return count;
    }

    static boolean feasible(BigInteger m, BigInteger n) {
        for (int d = 0; d <= 9; d++) {
            if (countDigit(m, d).compareTo(n) > 0) return false;
        }
        return true;
    }

    public static void main(String[] args) throws IOException {
        String content = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        String token = content.split("\\s+")[0];
        BigInteger n = new BigInteger(token);

        // The answer is at most 10n: numbers ending in digit 1 alone
        // contribute one press of key 1 every ten numbers.
        BigInteger lo = BigInteger.ZERO;
        BigInteger hi = n.multiply(BigInteger.TEN);
        while (lo.compareTo(hi) < 0) {
            BigInteger mid = lo.add(hi).add(BigInteger.ONE).shiftRight(1);
            if (feasible(mid, n)) lo = mid;
            else hi = mid.subtract(BigInteger.ONE);
        }
        System.out.println(lo);
    }
}
