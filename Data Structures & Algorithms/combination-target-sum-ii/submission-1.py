class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        candidates.sort()
        ans = []
        path = []

        def helper(i,remain):
            if remain == 0 :
                ans.append(path.copy())
                return
            if i>=len(candidates) or remain <0:
                return

            path.append(candidates[i])
            helper(i+1,remain-candidates[i])
            path.pop()
            while i+1< len(candidates) and candidates[i] ==candidates[i+1]:
                i+=1
            helper(i+1,remain)
        
        helper(0,target)
        return ans