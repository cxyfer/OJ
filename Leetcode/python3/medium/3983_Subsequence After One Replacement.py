#
# @lc app=leetcode id=3983 lang=python3
#
# [3983] Subsequence After One Replacement
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution1a:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # f[i][k] = j
        # 表示 t 前 i 個字元的子序列，可以匹配到 s 的前 j 個字元
        # k 表示剩餘的替換次數 (本題為 1)，這樣寫可以擴展到多次替換的情況

        @cache
        def dfs(i: int, left: int) -> bool:
            if i < 0:
                return 0
            j = dfs(i - 1, left)
            if j < n:
                if s[j] == t[i]:
                    j += 1
                if left > 0:
                    j = max(j, dfs(i - 1, left - 1) + 1)
            return j

        return dfs(m - 1, 1) == n


class Solution1b:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # f[i][k] = j
        # 表示 t 前 i 個字元的子序列，可以匹配到 s 的前 j 個字元
        # k 表示剩餘的替換次數 (本題為 1)
        f = [[0, 0] for _ in range(m + 1)]
        for i, ch in enumerate(t, 1):
            for k in range(2):
                j = f[i - 1][k]
                if j < n:
                    if s[j] == ch:
                        j += 1
                    if k > 0:
                        j = max(j, f[i - 1][k - 1] + 1)
                f[i][k] = j
        return f[m][1] == n


class Solution1c:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)

        # f[i][k] = j
        # 表示 t 前 i 個字元的子序列，可以匹配到 s 的前 j 個字元
        # k 表示剩餘的替換次數 (本題為 1)，這裡滾動掉 i 這一維，f0 / f1 對應 k = 0 / 1
        f0 = f1 = 0
        for ch in t:
            f0, f1 = (
                f0 + 1 if f0 < n and s[f0] == ch else f0,
                max(f1 + 1 if f1 < n and s[f1] == ch else f1, f0 + 1 if f0 < n else f1),
            )
        return f1 == n


# Solution = Solution1a
# Solution = Solution1b
Solution = Solution1c
# @lc code=end

sol = Solution()
print(sol.canMakeSubsequence("az", "bzy"))  # True