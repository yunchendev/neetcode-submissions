class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [[1, 0], [-1, 0], [0, -1], [0, 1]]

        rows, cols = len(grid), len(grid[0])
        islands = 0

        def dfs(r, c):
            if (r >= 0 and r < rows and c >= 0 and c < cols and grid[r][c] == "1"):
                grid[r][c] = "0"
                for dr, dc in directions:
                    dfs(r + dr, c + dc)
            else:
                return

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    dfs(r, c)
                    islands += 1
        
        return islands

            
