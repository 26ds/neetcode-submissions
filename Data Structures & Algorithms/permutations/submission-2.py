class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        

        def helper (i):
            if i == len(nums):
                return [[]]


            perms = helper(i+1)#得到了来自下一层的 （比如 1 获得了2的）
            curr_perm = []      
            for n in perms:    #
                for j in range(len(n)+1): # range loop is [)
                    ncopy = n.copy()
                    ncopy.insert(j,nums[i])
                    #插入好了放在哪里呢引导我一下
                    curr_perm.append(ncopy)
            return curr_perm #传给上一层  （比如 1继续传给0）
        return helper(0)

