class Solution {
    public long maxKelements(int[] nums, int k) {

        
        PriorityQueue<Integer> queue = new PriorityQueue<>(Collections.reverseOrder());

        for (int num : nums) {
            queue.offer(num);
        }

        long result = 0;
        for (int i=0; i < k ; i++) {
            int val = queue.poll();
            result += val;
            queue.offer((val + 2) / 3 );
        }

        return result;


    }
}
