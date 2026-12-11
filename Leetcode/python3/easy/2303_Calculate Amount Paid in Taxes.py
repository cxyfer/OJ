#
# @lc app=leetcode id=2303 lang=python3
#
# [2303] Calculate Amount Paid in Taxes
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def calculateTax(self, brackets: list[list[int]], income: int) -> float:
        ans = 0
        rem = income
        lower = 0
        for upper, percent in brackets:
            taxable = min(rem, upper - lower)
            ans += taxable * percent / 100
            rem -= taxable
            if rem == 0:
                break
            lower = upper
        return ans
# @lc code=end

