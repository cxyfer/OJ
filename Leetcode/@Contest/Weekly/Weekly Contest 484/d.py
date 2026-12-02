import math
from typing import *
from collections import *
from functools import *
from heapq import *
from bisect import *
from itertools import *
from operator import *

"""
二進位貪心
原題: https://atcoder.jp/contests/arc146/tasks/arc146_b
"""


class Solution:
    def maximumAND(self, nums: List[int], k: int, m: int) -> int:
        B = (max(nums) + k).bit_length()
        ans = 0
        for b in range(B, -1, -1):
            tgt = ans | (1 << b)

            def cost(x):
                if (x & tgt) == tgt:
                    return 0
                else:
                    msb = (tgt & ~x).bit_length() - 1
                    y = ((x >> msb) + 1) << msb
                    y |= tgt & ((1 << msb) - 1)
                    return y - x

            if sum(sorted(cost(x) for x in nums)[:m]) <= k:
                ans |= 1 << b
        return ans


sol = Solution()
print(sol.maximumAND([82, 55, 96, 50, 71, 83, 45, 69, 32], 50, 4))  # 88

[82, 55, 96, 50, 71, 83, 45, 69, 32]
