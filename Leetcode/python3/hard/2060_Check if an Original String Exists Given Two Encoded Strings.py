#
# @lc app=leetcode id=2060 lang=python3
#
# [2060] Check if an Original String Exists Given Two Encoded Strings
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if i < n1 and s1[i].isdigit():
                x = 0
                for k in range(i, n1):
                    if not s1[k].isdigit():
                        break
                    x = x * 10 + int(s1[k])
                    if dfs(k + 1, j, diff - x):
                        return True

            if j < n2 and s2[j].isdigit():
                x = 0
                for k in range(j, n2):
                    if not s2[k].isdigit():
                        break
                    x = x * 10 + int(s2[k])
                    if dfs(i, k + 1, diff + x):
                        return True

            if i < n1 and j < n2 and diff == 0 and s1[i] == s2[j]:
                if dfs(i + 1, j + 1, diff):
                    return True

            if i < n1 and not s1[i].isdigit() and diff > 0:
                if dfs(i + 1, j, diff - 1):
                    return True

            if j < n2 and not s2[j].isdigit() and diff < 0:
                if dfs(i, j + 1, diff + 1):
                    return True
                    
            return False

        return dfs(0, 0, 0)
# @lc code=end

sol = Solution()
print(sol.possiblyEquals("x94", "x14"))  # False