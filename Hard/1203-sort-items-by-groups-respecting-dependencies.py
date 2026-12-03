class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        from collections import defaultdict, deque

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_graph = [[] for _ in range(m)]
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo(graph, indegree, nodes):
            q = deque(i for i in nodes if indegree[i] == 0)
            order = []

            while q:
                u = q.popleft()
                order.append(u)

                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)

            return order if len(order) == len(nodes) else []

        group_order = topo(group_graph, group_indegree, range(m))
        if not group_order:
            return []

        item_order = topo(item_graph, item_indegree, range(n))
        if not item_order:
            return []

        grouped = defaultdict(list)
        for item in item_order:
            grouped[group[item]].append(item)

        result = []
        for g in group_order:
            result.extend(grouped[g])

        return result