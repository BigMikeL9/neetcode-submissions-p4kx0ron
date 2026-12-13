class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        res = 0

        def dfs(r, c):
            if r > ROWS - 1 or c > COLS - 1 or r < 0 or c < 0 or grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0

            left = dfs(r + 1, c)
            right = dfs(r - 1, c)
            up = dfs(r, c + 1)
            down = dfs(r, c - 1)

            return 1 + left + right + up + down

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    res = max (res, dfs(r, c))

        return res

        # Time: O(m * n)
        # Space O(m * n)

        