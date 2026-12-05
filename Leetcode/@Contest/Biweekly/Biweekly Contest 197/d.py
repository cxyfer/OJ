import math
from typing import *
from collections import *
from functools import *
from heapq import *
from bisect import *
from itertools import *
from operator import *
from math import inf

"""
## Q4. ||前後綴分解|| + ||可達性 0-1 背包||
從數據範圍可以猜到跟值域有關，而這種拆成兩半的題目可以考慮前後綴分解，將問題拆成「前綴中恰好選 k 個元素是否能湊出value」與「後綴中恰好選 k 個元素是否能湊出 value」兩個子問題，最後再檢查兩個集合是否有交集。

其中從前 i 個元素中恰好選 k 個元素能否湊出 value，正是經典的 0-1 背包問題，且因為值域的範圍不大，故可以用集合 / bitset 來優化最後一個維度。

O(n^2 * U), U = n * max(A)
"""


# 1 <= nums.length <= 50
# -20 <= nums[i] <= 20
# -1000 <= U <= 1000


class Solution:
    def longestMirrorSubsequence(self, nums: list[int]) -> int:
        # 前後綴分解
        # 前 i 個中選 k 個是否能湊出 val

        n = len(nums)

        @cache
        def dfs1(i, k) -> set:
            if k == 0:
                return {0}
            if k > i + 1:
                return set()
            x = nums[i]
            # 選或不選
            res1 = dfs1(i - 1, k)
            res2 = {x + y for y in dfs1(i - 1, k - 1)}
            return res1 | res2

        @cache
        def dfs2(i, k) -> set:
            if k == 0:
                return {0}
            if k > n - i:
                return set()
            x = nums[i]
            # 選或不選
            res1 = dfs2(i + 1, k)
            res2 = {x + y for y in dfs2(i + 1, k - 1)}
            return res1 | res2

        for k in range(n // 2, 0, -1):
            for i in range(n):
                if i + 1 < k or n - i - 2 < k:
                    continue
                if dfs1(i, k) & dfs2(i + 2, k):
                    return 2 * k + 1

            for i in range(n):
                if i + 1 < k or n - i - 1 < k:
                    continue
                if dfs1(i, k) & dfs2(i + 1, k):
                    return 2 * k
        return 1
