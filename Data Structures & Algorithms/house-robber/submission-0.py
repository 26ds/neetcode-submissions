class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums)==1:
            return nums[0]
        dp = [1]*len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[0],nums[1])
        n=len(nums)
        for i in range(2,n):
            dp[i] = max(nums[i]+dp[i-2],dp[i-1])#选择当前数字就可以加上数字and the max value from the previous 2 values； 不选择 就只能选择 max value from the house next to iit
            
        return dp[-1]
        #len =2 return dp[-1] which is the last one of dp