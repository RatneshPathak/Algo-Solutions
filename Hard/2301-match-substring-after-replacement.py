class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        from collections import defaultdict

        graph = defaultdict(set)

        for old, new in mappings:
            graph[old].add(new)

        m = len(sub)

        for i in range(len(s) - m + 1):
            for j in range(m):
                if sub[j] != s[i + j] and s[i + j] not in graph[sub[j]]:
                    break
            else:
                return True

        return False