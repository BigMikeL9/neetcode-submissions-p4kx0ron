class Solution:
    def climbStairs(self, n: int) -> int:
        cache = defaultdict(int)

        def dfs(node):
            if node in cache:
                return cache[node]

            if node > n:
                return 0

            if node == n:
                return 1

            left = dfs(node + 1)
            right = dfs(node + 2)

            cache[node] = left + right
            
            return cache[node]

        return dfs(0)

        # Time: O(n)
        # Space: O(n)

            