class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        res = 0

        def dfs(r, c):
            if r > ROWS - 1 or c > COLS - 1 or r < 0 or c < 0:
                return

            if grid[r][c] == "0":
                return

            grid[r][c] = "0"

            left = dfs(r - 1, c)
            right = dfs(r + 1, c)
            up = dfs(r, c + 1)
            down = dfs(r, c - 1)

            return

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    dfs(r, c)
                    res += 1      

        return res

        # Time: O(V * E)
        # Space: O(V * E)