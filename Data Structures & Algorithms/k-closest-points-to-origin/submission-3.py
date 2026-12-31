class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        #1: heapify the points with the distance and put the distanc einto the the first sppot

        minheap = [[x*x+y*y,x,y] for x,y in points]
        heapq.heapify(minheap)

        # pop and get the smallest elements from the heap for k times 
        return[heapq.heappop(minheap)[1:] for _ in range(k)]