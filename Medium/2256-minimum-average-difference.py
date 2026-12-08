class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        total = sum(nums)
        prefix = 0
        min_diff = float('inf')
        result = 0
        n = len(nums)

        for i in range(n):
            prefix += nums[i]

            left_avg = prefix // (i + 1)
            right_avg = (total - prefix) // (n - i - 1) if i < n - 1 else 0

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                result = i

        return result