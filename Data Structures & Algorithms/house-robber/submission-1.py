class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if not nums:
            return 0
        
        two = nums[0]
        one = max( nums[0],nums[1])

        for i in range(2,len(nums)):
            temp = one
            one = max(nums[i]+ two, one)
            two = temp
        return one