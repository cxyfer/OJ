#
# @lc app=leetcode id=1201 lang=python3
#
# [1201] Ugly Number III
#

# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. 二分 + 排容原理
第 k 小 => 二分比 x 小的數的個數

2. 二分搜尋 + 排容原理 + 集合枚舉
Similar to 3116. Kth Smallest Amount With Single Denomination Combination
"""
# @lc code=start
class Solution1:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def check(x: int) -> bool:
            cnt = x // a + x // b + x // c
            cnt -= x // lcm(a, b) + x // lcm(a, c) + x // lcm(b, c)
            cnt += x // lcm(a, b, c)
            return cnt >= n

        # return bisect_left(range(min([a, b, c]) * n), True, key=check)
        left = 0
        right = min(a, b, c) * n
        while left <= right:
            mid = (left + right) // 2
            if check(mid):
                right = mid - 1
            else:
                left = mid + 1
        return left


class Solution2:
    def nthUglyNumber(self, k: int, a: int, b: int, c: int) -> int:
        def check(m: int) -> bool:  # 計算比 m 小的組合數量有幾個，返回 m 是否在第 n 小的組合以後
            cnt = 0
            for i in range(1, 1 << 3):
                cur = 1  # lcm
                for j, x in enumerate([a, b, c]):
                    if i >> j & 1:
                        cur = math.lcm(cur, x)
                cnt += m // cur if i.bit_count() & 1 else -(m // cur)
            return cnt >= k

        # return bisect_left(range(min([a, b, c]) * k), True, key=check)
        left, right = k - 1, min([a, b, c]) * k  # [left, right]
        while left <= right:
            mid = (left + right) // 2
            if check(mid):
                right = mid - 1
            else:
                left = mid + 1
        return left


Solution = Solution1
# Solution = Solution2
# @lc code=end

