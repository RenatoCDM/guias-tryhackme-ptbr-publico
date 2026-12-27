import java.lang.reflect.Field;

public class AnalyzeAdvanced {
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
        int[] keys = {2, 95, classHash, methodHash, classHash + methodHash};
        char[] intermediate = encrypted.toCharArray();
        for (int i = 0; i < intermediate.length; i++) {
            intermediate[i] ^= keys[i % 5];
            intermediate[i] ^= i & 2;
        }
        String password = new String(intermediate);
        System.out.println(password);
    }
}
