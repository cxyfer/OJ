import math
from typing import *
from collections import *
from functools import *
from heapq import *
from bisect import *
from itertools import *
from operator import *


class Solution:
    def residuePrefixes(self, s: str) -> int:
        ans = 0
        st = set()
        for i, c in enumerate(s, start=1):
            st.add(c)
            ans += i % 3 == len(st)
        return ans
