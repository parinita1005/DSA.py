from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = defaultdict(list)
        groupGraph = defaultdict(list)

        itemDegree = [0] * n
        groupDegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                itemGraph[prev].append(i)
                itemDegree[i] += 1

                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupDegree[group[i]] += 1

        def topoSort(graph, degree, size):
            q = deque(i for i in range(size) if degree[i] == 0)
            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    degree[nei] -= 1

                    if degree[nei] == 0:
                        q.append(nei)

            return result if len(result) == size else []

        itemOrder = topoSort(itemGraph, itemDegree, n)
        groupOrder = topoSort(groupGraph, groupDegree, m)

        if not itemOrder or not groupOrder:
            return []

        groups = defaultdict(list)

        for item in itemOrder:
            groups[group[item]].append(item)

        result = []

        for g in groupOrder:
            result.extend(groups[g])

        return result
        