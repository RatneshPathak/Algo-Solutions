class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        active = 0
        extra_right = -1

        for i in range(n):
            active += diff[i]

            if i <= extra_right or active > 0:
                continue

            ans += 1
            pos = min(n - 1, i + 1)
            extra_right = min(n - 1, pos + 1)

        return ans