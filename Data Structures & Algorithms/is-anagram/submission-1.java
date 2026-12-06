class Solution {
    
    public boolean isAnagram(String s, String t) {
        Map<Character, Integer> s_map = new HashMap<>();
        Map<Character, Integer> t_map = new HashMap<>();

        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (!s_map.containsKey(c)) {
                s_map.put(c, 1);
            } else {
                int currVal = s_map.get(c);
                s_map.put(c, currVal + 1);
            }
        }

        for (int i = 0; i < t.length(); i++) {
            char c = t.charAt(i);
            if (!t_map.containsKey(c)) {
                t_map.put(c, 1);
            } else {
                int currVal = t_map.get(c);
                t_map.put(c, currVal + 1);
            }
         }

         return s_map.equals(t_map);
    }
}
