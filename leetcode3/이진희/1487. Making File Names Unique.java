import java.util.HashMap;
import java.util.Map;

class Solution {
    public String[] getFolderNames(String[] names) {
        String[] ans = new String[names.length];
        Map<String, Integer> map = new HashMap<>();

        for (int i = 0; i < names.length; i++) {
            String name = names[i];
            if (!map.containsKey(name)) {
                ans[i] = name;
                map.put(name, 1);
            } else {
                int k = map.get(name);
                String candidate = name + "(" + k + ")";
                while (map.containsKey(candidate)) {
                    k++;
                    candidate = name + "(" + k + ")";
                }
                ans[i] = candidate;
                map.put(name, k + 1);
                map.put(candidate, 1);
            }
        }

        return ans;
    }
}