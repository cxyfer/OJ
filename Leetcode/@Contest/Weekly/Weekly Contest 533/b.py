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
    def extremumRatioSum(self, nums: list[int]) -> int:
        ans = 0
        for _, lst in groupby(nums):
            ln = len(list(lst))
            ans += ln * (ln + 1) // 2
        return ans
