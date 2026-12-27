class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        

        def helper(i):# Return all permutations of nums[i:]

            if i == len(nums):
                return [[]]

            perms = helper(i+1)
            #那我在这一步的时候我其实想到的是后面一个的 这个顺序如何去想：i-》i+1我不太可以表述清楚我在这里困惑虽然。 以及 我为什么可以信任他一定会给我23 32 这种东西
            res =  []
            for p in perms:
                for j in range (len(p)+1):
                    pcopy = p.copy()
                    pcopy.insert(j,nums[i])
                    res.append(pcopy)
            #我现在做好了插入的这个动作 我该如何返回 以及 继续我的递归
            return res
        
        return helper(0)