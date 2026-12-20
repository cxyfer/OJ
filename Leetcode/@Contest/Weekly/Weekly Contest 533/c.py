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

MOD = int(1e9) + 7


class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        f = defaultdict(int)
        for x in range(1, nums[0] + 1):
            f[x] = 1

        for x in nums[1:]:
            nf = defaultdict(int)
            for y in range(1, x + 1):
                nf[y] = (f[y - 1] + f[y] + f[y + 1]) % MOD
            f = nf
        return sum(f.values()) % MOD
        # @cache
        # def dfs(i: int, x: int) -> int:
        #     if i == n:
        #         return 1
        #     res = 0
        #     for y in range(max(1, x - 1), min(nums[i], x + 1) + 1):
        #         res += dfs(i + 1, y)
        #     return res % MOD

        # ans = 0
        # for x in range(1, nums[0] + 1):
        #     ans += dfs(1, x)
        # dfs.cache_clear()
        # return ans % MOD
