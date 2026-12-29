class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        from array import array

        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        size = 1 << n
        dp = array('i', [-1]) * size
        dp[0] = 0

        for mask in range(size):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1
            remaining = (size - 1) ^ mask

            while remaining:
                bit = remaining & -remaining
                remaining -= bit

                v = bit.bit_length() - 1

                if (pre[v] & mask) == pre[v]:
                    new_mask = mask | bit
                    profit = dp[mask] + score[v] * pos

                    if profit > dp[new_mask]:
                        dp[new_mask] = profit

        return dp[-1]