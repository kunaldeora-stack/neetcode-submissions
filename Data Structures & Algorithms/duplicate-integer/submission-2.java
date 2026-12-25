class Solution {
    public boolean hasDuplicate(int[] nums) {

        Map<Integer, Boolean> seen = new HashMap<>();
        for(int i=0; i < nums.length; i++) {
            int number = nums[i];

            if (seen.containsKey(number)) {
                return true;
            } else {
                seen.put(number, true);
            }
        }
        return false;
    }
}