#
# @lc app=leetcode id=4128 lang=python3
#
# [4128] Weighted Range Sum Queries
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class BIT:  # PURQ, 1-based
    __slots__ = ["tree"]

    def __init__(self, n: int):
        self.tree = [0] * (n + 1)

    def add(self, k: int, x: int) -> None:  # 令 nums[k] += x
        while k < len(self.tree):
            self.tree[k] += x
            k += k & -k

    def preSum(self, k: int) -> int:  # 求 nums[1...k] 之和
        res = 0
        while k > 0:
            res += self.tree[k]
            k -= k & -k
        return res

    def query(self, l: int, r: int) -> int:  # 求 nums[l...r] 之和
        if l > r:
            return 0
        return self.preSum(r) - self.preSum(l - 1)


class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)

        bit1 = BIT(n)
        bit2 = BIT(n)

        for i, x in enumerate(nums, start=1):
            bit1.add(i, x)
            bit2.add(i, i * x)

        ans = []
        for op, *args in queries:
            if op == 1:
                i, v = args
                d = v - nums[i]
                bit1.add(i + 1, d)
                bit2.add(i + 1, (i + 1) * d)
                nums[i] = v
            else:
                l, r = map(lambda x: x + 1, args)
                s1 = bit1.query(l, r)
                s2 = bit2.query(l, r)
                ans.append(s2 - (l - 1) * s1)
        return ans
# @lc code=end

