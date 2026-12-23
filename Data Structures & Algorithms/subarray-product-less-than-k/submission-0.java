class Solution {
    public int numSubarrayProductLessThanK(int[] nums, int k) {

        int result = 0;
        int product = 1;
        int l = 0;

        for (int r =0; r < nums.length ; r++) {
            product *= nums[r];
            while (l <= r && product >= k) {
                product /= nums[l++];
            }
            result += (r - l + 1);
        }

        return result;

        
    }
}