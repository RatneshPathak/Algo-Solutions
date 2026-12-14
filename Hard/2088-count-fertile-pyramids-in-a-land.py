class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(g):
            dp = [0] * n
            ans = 0

            for i in range(m - 1, -1, -1):
                ndp = g[i][:]

                for j in range(1, n - 1):
                    if g[i][j] == 1:
                        ndp[j] = 1 + min(dp[j - 1], dp[j], dp[j + 1])
                        ans += ndp[j] - 1

                dp = ndp

            return ans

        return count(grid) + count(grid[::-1])