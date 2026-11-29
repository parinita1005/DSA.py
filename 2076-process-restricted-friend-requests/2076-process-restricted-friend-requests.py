class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        result = []

        for u, v in requests:
            pu, pv = find(u), find(v)
            valid = True

            if pu != pv:
                for x, y in restrictions:
                    px, py = find(x), find(y)

                    if (px == pu and py == pv) or (px == pv and py == pu):
                        valid = False
                        break

            if valid:
                parent[pu] = pv

            result.append(valid)

        return result
        