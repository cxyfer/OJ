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
    def findMirrorException(self, nums: list[int]) -> int:
        vis = set(nums)
        for x in nums:
            t = x
            y = 0
            while t:
                t, d = divmod(t, 10)
                y = y * 10 + d
            if y not in vis:
                return x
        return -1
