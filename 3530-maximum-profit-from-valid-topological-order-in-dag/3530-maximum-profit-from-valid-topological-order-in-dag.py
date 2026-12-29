from functools import lru_cache
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0]*n
        for u,v in edges:
             pre[v] |= 1 << u
        @lru_cache(None)
        def dp(mask):
            if mask == (1<<n)-1:
                return 0
            ans = float("-inf")
            pos = bin(mask).count('1')+1
            for i in range(n):
                if not (mask & (1 << i)) and (mask & pre[i]) == pre[i]:
                    ans = max(ans, score[i] * pos +
                                                 dp(mask | (1 << i)))
            return ans
        return dp(0)


        