import java.lang.reflect.Field;

public class AnalyzeExtreme {
    static int hash(String s) {
        int h = 0;
        for (int i = 0; i < s.length(); i++) h = 31 * h + s.charAt(i);
        return h;
    }

    public static void main(String[] args) throws Exception {
        Field f = Class.forName("1").getDeclaredField("a");
        f.setAccessible(true);
        String encrypted = ((String[]) f.get(null))[2];
        int classHash = hash("0");
        int methodHash = hash("main");
        int[] keys = {4, 77, classHash, methodHash, methodHash - classHash};
        char[] password = encrypted.toCharArray();
        for (int i = 0; i < password.length; i++) {
            password[i] ^= keys[i % 5] ^ (i & 4) ^ 3;
        }
        System.out.println(new String(password));
    }
}
