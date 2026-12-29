class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        R,C = len(grid),len(grid[0])
        area = 0
        visited = set()
        directions = [(0,-1),(0,1),(-1,0),(1,0)]

        def bfs(r,c):
            q = collections.deque()
            visited.add((r,c))
            q.append((r,c))
            currArea = 0
            while q:
#current
                for i in range (len(q)):
                    r,c = q.popleft()
                    currArea += 1
                    for cr, cc in directions:
                        nr = r+cr
                        nc = c+cc

                        if min(nr,nc) <0 or nr>=R or nc>=C or grid[nr][nc] == 0 or (nr,nc) in visited:
                            continue
                        visited.add((nr,nc))
                        q.append((nr,nc))
            return currArea
            # if currArea >area:
            #     area =currArea
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == 1 and grid[r][c] not in visited:
                    currArea = bfs(r,c)
                    if currArea >area:
                        area = currArea
        
        return area