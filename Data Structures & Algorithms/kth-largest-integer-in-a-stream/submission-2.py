class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        #self.xxx = xxx 的作用是让别的方法、或者下一次调用还能拿到它。
        self.minheap = nums
        self.k = k
        minheap = heapq.heapify(self.minheap)
        while len(self.minheap)>self.k:
            heapq.heappop(self.minheap)
        #heapify the nums and keep popping until it is size k, so the kth biggest is the smallest in the minheap
        

    def add(self, val: int) -> int:
        # we need k and minheap in this function
        heapq.heappush(self.minheap,val)
        while len(self.minheap)>self.k:
            heapq.heappop(self.minheap)
        return self.minheap[0]


        
