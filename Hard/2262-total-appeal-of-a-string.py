class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        total = 0
        appeal = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            appeal += i - last[idx]
            total += appeal
            last[idx] = i

        return total