class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # while len(stones)>1:
        #      x = sorted(stones)
        #      a = x.pop()
        #      b = x.pop()
        #      if a>b:
        #         x.append(a-b)
        #      elif a<b:
        #         x.append(b-a)
        # return stones N^2logN = NlogN+(n-1)logN-1+...+
        # we 4just need max/ min elemetgs, sort the whole array is wasted effort
        # use max heap and  apply negative sign on th minheap
        minheap = [-s for s in stones]
        heapq.heapify(minheap) #O n
        while len(minheap)>1:
            a=heapq.heappop(minheap) #logn
            b=heapq.heappop(minheap)
            if a<b:
                heapq.heappush(minheap,a-b) #logn
            elif a>b: #-7>-8
                heapq.heappush(minheap,b-a)
        
        return -minheap[0] if minheap else 0
            

         