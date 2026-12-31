class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        if len(stones) ==1:
            return stones[0]
        #maxheap
        s = [-x for x in stones]
        heapq.heapify(s)

        while len(s)>1:
            heaviest = -heapq.heappop(s)
            heaviest2 = -heapq.heappop(s)
            heapq.heappush(s,heaviest2-heaviest )

# the result is still 0 because we push 0 if the weight is the same so that even if there is no eleemt lleft we willl still return 0
        return -s[0]