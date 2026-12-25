class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        path = []
        ans = []
        def helper(s):
            if s >= len(nums):
                ans.append(path.copy())
                return 


            path.append(nums[s])
            helper(s+1)
            path.pop()
            helper(s+1)
        helper(0)
        return ans
        