#
# @lc app=leetcode id=161 lang=python3
#
# [161] One Edit Distance
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def isOneEditDistance(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        
        if n > m:
            n, m = m, n
            s, t = t, s

        if m - n > 1:
            return False

        if n == m:
            return sum(a != b for a, b in zip(s, t)) == 1

        for i in range(n):
            if s[i] != t[i]:
                return s[i:] == t[i + 1:]
                
        return n + 1 == m
# @lc code=end

sol = Solution()
print(sol.isOneEditDistance("ab", "acb"))  # True
print(sol.isOneEditDistance("", ""))  # False
print(sol.isOneEditDistance("a", ""))  # True