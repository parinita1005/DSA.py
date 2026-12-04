class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(str(s))
        for i in range(len(str(s))):
          if s[i] == s[n - i - 1]:
            return i
        return -1
        