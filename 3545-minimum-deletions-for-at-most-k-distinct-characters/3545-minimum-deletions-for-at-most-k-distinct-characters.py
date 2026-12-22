class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch,0)+1
            values = sorted(freq.values())
            n = len(values)
        if n<=k:
            return 0
        return sum(values[:n-k])