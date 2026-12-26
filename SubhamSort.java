import java.math.BigInteger;
import java.util.Arrays;

/**
 * SUBHAM SORT research baseline v0.1.
 *
 * A direct O(n^2) rank-position baseline, not a claim of novelty.
 * BigInteger supports arbitrary-size positive and negative integers.
 */
public class SubhamSort {

    /**
     * Returns a stable, nondecreasing copy.
     *
     * For each occurrence i:
     * rank(i) = count(values[j] < values[i])
     *           + count(j < i && values[j] == values[i])
     *
     * Time: O(n^2); auxiliary output space: O(n).
     */
    public static BigInteger[] sort(BigInteger[] values) {
        int n = values.length;
        BigInteger[] output = new BigInteger[n];

        for (int i = 0; i < n; i++) {
            int rank = 0;
            for (int j = 0; j < n; j++) {
                int cmp = values[j].compareTo(values[i]);
                if (cmp < 0 || (cmp == 0 && j < i)) {
                    rank++;
                }
            }
            output[rank] = values[i];
        }
        return output;
    }

    public static void main(String[] args) {
        BigInteger[] sample = {
            new BigInteger("8"),
            new BigInteger("-2"),
            new BigInteger("5"),
            new BigInteger("1"),
            new BigInteger("5"),
            new BigInteger("-7")
        };

        System.out.println("Input : " + Arrays.toString(sample));
        System.out.println("Output: " + Arrays.toString(sort(sample)));
    }
}
