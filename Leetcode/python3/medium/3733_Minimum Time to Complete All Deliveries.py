#
# @lc app=leetcode id=3733 lang=python3
#
# [3733] Minimum Time to Complete All Deliveries
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. 二分答案
2. 數學

reference: 
- 方法二: https://leetcode.cn/problems/minimum-time-to-complete-all-deliveries/solutions/3821373/liang-chong-fang-fa-er-fen-da-an-shu-xue-vyqv
"""
# @lc code=start
class Solution1:
    def minimumTime(self, d: List[int], r: List[int]) -> int:
        d1, d2 = d
        r1, r2 = r
        l = lcm(r1, r2)

        def check(t: int) -> bool:
            # return d1 <= t - t // r1 and d2 <= t - t // r2 and d1 + d2 <= t - t // l
            k1, k2 = t - t // r1, t - t // r2
            k = k1 - (t // r2 - t // l)  # 兩個都可以出動的時間
            k1, k2 = k1 - k, k2 - k
            if k1 + k < d1:
                return False
            k -= max(d1 - k1, 0)
            return k2 + k >= d2

        left, right = d1 + d2, (d1 + d2) << 1
        while left <= right:
            mid = (left + right) // 2
            if check(mid):
                right = mid - 1
            else:
                left = mid + 1
        return left


class Solution2:
    def minimumTime(self, d: List[int], r: List[int]) -> int:
        d1, d2 = d
        r1, r2 = r
        l = lcm(r1, r2)

        def calc(d: int, r: int) -> int:
            return d + (d - 1) // (r - 1)

        return max(calc(d1, r1), calc(d2, r2), calc(d1 + d2, l))


Solution = Solution1
# Solution = Solution2
# @lc code=end

