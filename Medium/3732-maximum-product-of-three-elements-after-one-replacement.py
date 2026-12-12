class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0

        for num in nums:
            x = abs(num)
            if x >= first:
                first, second = x, first
            elif x > second:
                second = x

        return first * second * 100000