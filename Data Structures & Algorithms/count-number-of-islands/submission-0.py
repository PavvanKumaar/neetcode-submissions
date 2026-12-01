class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        islands = 0
        visited = set()
        def bfs(i,j):
            q = collections.deque()
            visited.add((i,j))
            q.append((i,j))
            while q:
                row,col = q.popleft()
                directions = [[1,0],[-1,0],[0,1],[0,-1]]
                for dr,dc in directions:
                    if (row+dr) in range(rows) and (col+dc) in range(cols) and grid[row+dr][col+dc] == "1" and (row+dr,col+dc) not in visited:
                        q.append((row+dr,col+dc))
                        visited.add((row+dr,col+dc))
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i,j) not in visited:
                    bfs(i,j)
                    islands+=1
        return islands
