
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = [0] * (n + 1)

        for f, _ in items:
            freq[f] += 1

        gains = [0] * (n + 1)
        for f in range(1, n + 1):
            gains[f] = sum(freq[x] for x in range(f, n + 1, f)) - 1

        cheapest = min(p for _, p in items)
        candidates = []

        for f, p in items:
            if gains[f] > 0 and p < 2 * cheapest:
                candidates.append((p - cheapest, gains[f]))

        candidates.sort()

        ans = budget // cheapest
        spent = 0
        count = 0
        i = 0

        while i < len(candidates):
            delta = candidates[i][0]
            capacity = 0

            while i < len(candidates) and candidates[i][0] == delta:
                capacity += candidates[i][1]
                i += 1

            take = min(capacity, (budget - spent) // (cheapest + delta))

            count += take
            spent += take * (cheapest + delta)

            ans = max(
                ans,
                2 * count + (budget - spent) // cheapest
            )

        return ans
