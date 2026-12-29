class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        R,C = len(grid), len(grid[0])
        visited =set()
        island =0
        q = deque()

        # store all visted 1s adjecnet to each other
        def bfs(r,c):

            q.append((r,c))
            visited.add((r,c))
            directions = [(0,-1),(0,1),(-1,0),(1,0)]

            while q:
                for i in range(len(q)):
                    r,c = q.popleft()#开始传播邻居

                    for cr, cc in directions:
                        nc = cc+c
                        nr = cr +r
                        if min(nc,nr) <0 or nc>=C or nr>=R or (nr,nc) in visited or grid[nr][nc] == "0":
                            continue
                        q.append((nr,nc))
                        visited.add((nr,nc))

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1" and (i,j) not in visited:
                    island +=1
                    bfs(i,j)
        return island
