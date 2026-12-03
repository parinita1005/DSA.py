class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            parent[find(a)] = find(b)

        for a, b in pairs:
            union(a, b)

        groups = {}

        for i in range(n):
            root = find(i)
            groups.setdefault(root, []).append(s[i])

        for root in groups:
            groups[root].sort(reverse=True)

        result = []

        for i in range(n):
            result.append(groups[find(i)].pop())

        return "".join(result)
        