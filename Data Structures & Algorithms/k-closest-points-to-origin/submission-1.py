class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:


        #sqrt((x1 - x2)^2 + (y1 - y2)^2)
        # iterate all points in the list  store the distance in another dictionaly with point: {distance:points}
        #also store them in the array
        # heapify the array
        # while k >0:
        # get the root
        # popping the root 
        # add to the corresponding points in the distance to res
#
        #x = defaultdict()
        minheap = []
        res = []
        for i in points:
           distance  =(i[0]**2+i[1]**2) **0.5
     #      x[distance] = i
           minheap.append((distance,i))
        #❌it could be the same distance for (1,0);(0,1)
        # so we use tuple to store the distance and the points together instead of dictionary
        #heap如何比较他们？都采用 Lexicographical Comparison（字典序比较）
        #1，[1,0] <4,[2,0] first compare的是:1 and 4, which find out 1 smaller than 4 t
        heapq.heapify(minheap)
#
        while k>0:
            k-=1
            curr_min = heapq.heappop(minheap)
            res.append(curr_min[1])
        
        return res


        