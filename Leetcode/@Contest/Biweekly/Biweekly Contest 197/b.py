import math
from typing import *
from collections import *
from functools import *
from heapq import *
from bisect import *
from itertools import *
from operator import *


class Solution:
    def decryptMessage(self, s: str) -> str:
        ans = []
        for word in s.split(" "):
            w, k = word.split("#")
            k = int(k) % 26
            lst = []
            for ch in w:
                c = (ord(ch) - ord("a") - k) % 26
                lst.append(chr(ord("a") + c))
            ans.append("".join(lst))
        return " ".join(ans)
