class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pre_nums = [0] * (n + 1)
        pre_cost = [0] * (n + 1)

        for i in range(n):
            pre_nums[i + 1] = pre_nums[i] + nums[i]
            pre_cost[i + 1] = pre_cost[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                curr = (
                    pre_nums[i] * (pre_cost[i] - pre_cost[j])
                    + k * (pre_cost[n] - pre_cost[j])
                )

                dp[i] = min(dp[i], dp[j] + curr)

        return dp[n]
        