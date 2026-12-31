class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        for ch in arr:
            if arr.count(ch)==1:
                k-=1
            if k == 0:
                return ch
        return ""
        

            

        