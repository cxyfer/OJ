#
# @lc app=leetcode id=1201 lang=python3
#
# [1201] Ugly Number III
#

# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
二分 + 排容原理
第 k 小 => 二分比 x 小的數的個數
"""
# @lc code=start
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def check(x: int) -> bool:
            cnt = x // a + x // b + x // c
            cnt -= x // lcm(a, b) + x // lcm(a, c) + x // lcm(b, c)
            cnt += x // lcm(a, b, c)
            return cnt >= n

        left = 0
        right = min(a, b, c) * n
        while left <= right:
            mid = (left + right) // 2
            if check(mid):
                right = mid - 1
            else:
                left = mid + 1
        return left
# @lc code=end

