class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        prefix_nums = [0] * n
        prefix_cost = [0] * (n + 1)

        total = 0
        for i in range(n):
            total += nums[i]
            prefix_nums[i] = total
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                segment_cost = prefix_cost[j + 1] - prefix_cost[i]
                remaining_cost = prefix_cost[n] - prefix_cost[j + 1]

                current = (prefix_nums[j] + k) * segment_cost
                current += dp[j + 1] + k * remaining_cost

                dp[i] = min(dp[i], current)

        return dp[0]