from bisect import *
from collections import *
from functools import *
from heapq import *
from itertools import *
from math import *
from operator import *
from random import *
from string import *
from typing import *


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
                idx, val = args
                d = val - nums[idx]
                i = idx + 1
                bit1.add(i, d)
                bit2.add(i, i * d)
                nums[idx] = val
            else:
                l, r = map(lambda x: x + 1, args)
                ans.append(bit2.query(l, r) - (l - 1) * bit1.query(l, r))
        return ans
