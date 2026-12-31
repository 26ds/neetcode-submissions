class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        if len(stones) ==1:
            return stones[0]
        
        s = [-x for x in stones]
        heapq.heapify(s)

        while len(s)>2:
            heaviest = -heapq.heappop(s)
            heaviest2 = -heapq.heappop(s)
            heapq.heappush(s,-abs(heaviest - heaviest2))


        return abs(s [0]-s [1])