class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        Sum  = 0
        n = len(nums)
        for i in range (n):
            minimum = maximum = nums[i]
            for j in range(i,n):
                minimum = min(minimum,nums[j])
                maximum = max(maximum , nums[j])
                total = maximum - minimum
                
                Sum+=total
        return Sum

        