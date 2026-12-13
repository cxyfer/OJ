#
# @lc app=leetcode id=1844 lang=python3
#
# [1844] Replace All Digits with Characters
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        ans = list(s)
        for i in range(1, n, 2):
            ans[i] = chr(ord(ans[i - 1]) + int(ans[i]))
        return ''.join(ans)
# @lc code=end

