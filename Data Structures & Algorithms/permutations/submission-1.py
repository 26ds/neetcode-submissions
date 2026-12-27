class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        perms = [[]]
        for n in nums:
            #当前数字，过每一个数字
            nextperms = []
            for p in perms :
                for j in range(len(p)+1):
                    #perms 每一个 组合 中的 每一个位子都可以插入当前数字
                    pcopy = p.copy()
                    pcopy.insert(j,n)
                    nextperms.append(pcopy)
            perms = nextperms
        
        return perms
        