#
# @lc app=leetcode id=4126 lang=python3
#
# [4126] Count Valid K-Distance Strings
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
MOD = int(1e9) + 7


class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        return pow(26, k, MOD) * pow(25, n - k, MOD) % MOD
# @lc code=end

