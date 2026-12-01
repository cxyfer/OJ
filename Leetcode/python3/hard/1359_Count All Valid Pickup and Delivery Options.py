#
# @lc app=leetcode id=1359 lang=python3
#
# [1359] Count All Valid Pickup and Delivery Options
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
DP & Combination
P(n) = P(n-1) * (C(2n-1, 2) + C(2n-1, 1))
"""
# @lc code=start
MOD = int(1e9) + 7


class Solution:
    def countOrders(self, n: int) -> int:
        ans = 1
        for i in range(2, n + 1):
            # cur = comb(2 * i - 1, 2) + comb(2 * i - 1, 1)
            cur = i * (2 * i - 1)  # comb(2 * i, 2)
            ans = ans * cur % MOD
        return ans
# @lc code=end

