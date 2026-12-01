class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        visited_pacific = set()
        visited_atlantic = set()
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        def dfs(i,j,visited):
            st = []
            st.append((i,j))
            visited.add((i,j))
            while st:
                row,col = st.pop()
                for dr,dc in directions:
                    if (row+dr) in range(rows) and (col+dc) in range(cols) and heights[row][col]<=heights[row+dr][col+dc] and (row+dr,col+dc) not in visited:
                        st.append((row+dr,col+dc))
                        visited.add((row+dr,col+dc))

        for i in range(rows):
            dfs(i,0,visited_pacific)
            dfs(i,cols-1,visited_atlantic)
        for j in range(cols):
            dfs(0,j,visited_pacific)
            dfs(rows-1,j,visited_atlantic)
        return list(visited_pacific & visited_atlantic)