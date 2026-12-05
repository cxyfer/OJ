import math
from typing import *
from collections import *
from functools import *
from heapq import *
from bisect import *
from itertools import *
from operator import *


class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        ans = 0
        numChildren += 1
        while numChildren > 0:
            ans += 1

            cur = 12
            x1 = min(numAdults, 4)
            numAdults -= x1
            cur -= x1

            x2 = min(numChildren, 12 - x1)
            numChildren -= x2

        return (ans - 1) * 5
