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


class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)

        # 前後綴分解，枚舉 boost ?
        def do(positions, revenue):
            f = [0] * (n + 1)
            for i, (pos, rev) in enumerate(zip(positions, revenue), start=1):
                j = bisect_right(positions, pos - gap)
                f[i] = max(f[i - 1], f[j] + rev)
            return f

        pre = do(positions, revenue)
        suf = do([-x for x in reversed(positions)], revenue[::-1])[::-1]

        ans = pre[n]
        for i, x in enumerate(positions):
            l = bisect_right(positions, x - 2 * gap, hi=i)
            r = bisect_left(positions, x + 2 * gap, lo=i + 1)
            ans = max(ans, pre[l] + revenue[i] * boost + suf[r])
        return ans
