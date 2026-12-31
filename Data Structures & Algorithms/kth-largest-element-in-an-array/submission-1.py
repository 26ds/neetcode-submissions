class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # use min heap eway to do it:heapify and keep popping until there is k elements:

        heapq.heapify(nums)
        while len(nums)>k:
            heapq.heappop(nums)
        return heapq.heappop(nums)
        # return the smallest of heap with k element
