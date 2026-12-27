class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        path = []
        ans = []
        def helper(i):
            if i>=len(nums):
                ans.append(path.copy())
                return
            
            path.append(nums[i])
            helper(i+1)
            path.pop()

            while i+1<len(nums) and nums[i] == nums[i+1]:
                i+=1
            # i is at the last duplicate number
            helper(i+1)
        helper(0)
        return ans