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
    def countValidStrings(self, n: int, k: int) -> int:
        return pow(26, k, MOD) * pow(25, n - k, MOD) % MOD
