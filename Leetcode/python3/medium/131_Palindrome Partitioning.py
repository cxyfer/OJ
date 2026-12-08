#
# @lc app=leetcode id=131 lang=python3
# @lcpr version=30202
#
# [131] Palindrome Partitioning
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
動態規劃，預處理出所有子字串是否為回文 O(n^2)
回溯法枚舉所有可能的分割：O(2^n)
"""
# @lc code=start
class Solution:


    def partition(self, s: str) -> List[List[str]]:
        n = len(s)

        # f[i][j] is True if s[i:j+1] is palindrome
        f = [[False] * n for _ in range(n)]  
        for i in range(n):
            f[i][i] = True
        for ln in range(2, n + 1):  # 枚舉長度 ln 和左端點 i，自然得到對應的右端點 j
            for i in range(n - ln + 1):
                j = i + ln - 1
                if s[i] == s[j]:  # 頭尾相同
                    # 若 長度為2 或 內部也是回文(從 f[i+1][j-1] 轉移)，則也是是回文
                    if ln == 2 or f[i + 1][j - 1]:
                        f[i][j] = True

        ans = []
        path = []

        def dfs(i: int) -> None:  # backtracking
            if i == n:
                ans.append(path[:])  # copy path
                return
            for j in range(i, n):  # 枚舉終點
                if f[i][j]:
                    path.append(s[i : j + 1])
                    dfs(j + 1)  #
                    path.pop()

        dfs(0)
        return ans
# @lc code=end

sol = Solution()
print(sol.partition("aab")) # [["a","a","b"],["aa","b"]]
print(sol.partition("a")) # [["a"]]

#
# @lcpr case=start
# "aab"\n
# @lcpr case=end

# @lcpr case=start
# "a"\n
# @lcpr case=end

#

