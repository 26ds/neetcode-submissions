class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        path = []

        def helper(i,remain):

            if remain == 0:
                ans.append(path.copy())
                return
            if remain <0 or i>=len(nums):
                return


            path.append(nums[i])
            #why not remain - = nums[i]
            # helper(i)
            helper(i,remain-nums[i])
            path.pop()
            helper(i+1, remain)
        helper(0,target)
        return ans
