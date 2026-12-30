class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        ## initialize with nums[0] to handle the negative nnumbers
        maxSub = nums[0]
        curSum = 0

        ## kandane algo; the algo says that we maintain the curSum
        ## whenever the curSum is negative we reset int
        ## we take max of curSum and maxSub at each poistion

        for n in nums:
            if curSum < 0:
                curSum = 0
            curSum += n
            maxSub = max(curSum, maxSub)
        return maxSub
        