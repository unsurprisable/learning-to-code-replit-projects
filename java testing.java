class Solution {
    public static String addBinary(String a, String b) {
        // convert both strings to same amount of bits
        String longString = b.length() > a.length() ? b : a;
        String shortString = longString == a ? b : a;
        int length = longString.length();
        if (a.length() != b.length()) {
            int difference = longString.length() - shortString.length();
            String leadingZeros = "0".repeat(difference);
            shortString = leadingZeros + shortString;
        }
        System.out.println("a:       " + longString);
        System.out.println("b:       " + shortString);
        // return shortString;

        // add the two strings
        String sum = new String();
        boolean carry = false;
        for (int i = length - 1; i >= 0; i--) {
            boolean val1 = longString.charAt(i) != '0';
            boolean val2 = val1 ^ carry;
            boolean val3 = shortString.charAt(i) != '0';

            char result = val2 ^ val3 ? '1' : '0';

            sum = result + sum;
            carry = ((val1 && carry) || (val2 && val3));
        }
        if (carry) sum = '1' + sum;
        return sum;
    }
}

public class Main {
    public static void main(String[] args) {
        System.out.println("Output: " + Solution.addBinary("10110", "11"));
    }
}

