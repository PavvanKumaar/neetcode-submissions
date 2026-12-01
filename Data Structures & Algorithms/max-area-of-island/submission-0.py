class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        max_area = 0
        def bfs(i,j):
            q = collections.deque()
            visited.add((i,j))
            q.append((i,j))
            curr_area = 1
            while q:
                row,col = q.popleft()
                directions = [[-1,0],[1,0],[0,1],[0,-1]]
                for dr,dc in directions:
                    
                    if (row+dr) in range(rows) and (col+dc) in range(cols) and grid[row+dr][col+dc] == 1 and (row+dr,col+dc) not in visited:
                        visited.add((row+dr,col+dc))
                        q.append((row+dr,col+dc))
                        curr_area +=1         
            return curr_area
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i,j) not in visited:
                    max_area = max(max_area,bfs(i,j))
        return max_area
