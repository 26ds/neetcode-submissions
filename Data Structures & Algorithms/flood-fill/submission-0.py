class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        R,C = len(image), len(image[0])
        visited = set()
        original = image[sr][sc]
        
        # base case : out of bound: <0; = RC; visited; 0
        def dfs(r,c):
            if r==R or c==C or min(r,c)<0 or (r,c) in visited or image[r][c] !=original:
                return
            

        #other case: we found a unviisted 
            visited.add((r,c))
            image[r][c] = color
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r,c+1)

        dfs(sr,sc)
        return image