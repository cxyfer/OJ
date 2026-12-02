import math
from typing import *
from collections import *
from functools import *
from heapq import *
from bisect import *
from itertools import *
from operator import *


class Solution:
    def countPairs(self, words: List[str]) -> int:
        ans = 0
        cnt = defaultdict(int)
        for w in words:
            d = tuple((ord(b) - ord(a)) % 26 for a, b in pairwise(w))
            ans += cnt[d]
            cnt[d] += 1
        return ans
