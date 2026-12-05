import math
from typing import *
from collections import *
from functools import *
from heapq import *
from bisect import *
from itertools import *
from operator import *

"""
## Q3. ||構造|| + ||分類討論||

由於 nums 都是正整數，前綴和嚴格遞增，故最多只會有一個位置的前綴和等於 k
因此只需要在前綴和等於 k 的位置 i 交換一次元素即可，

考慮交換方式：
1. 顯然當 nums[i] != nums[i + 1] 時，可以直接交換 nums[i] 與 nums[i + 1]
2. 否則可以往後找第一個 != nums[i] 的元素與 nums[i] 交換；
3. 或往前找 != nums[i] 的元素與 nums[i + 1] 交換

我的賽時做法有先排序確保發生交換後前綴和一定 > k，也比較好理解為什麼。但其實好像沒必要排序，不過證明比較麻煩。

O(n)
"""

class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        s = sum(nums)
        if s == k:
            return []

        s = 0
        for i in range(n - 1):
            s += nums[i]
            if s > k:
                break
            elif s == k:
                if nums[i] != nums[i + 1]:
                    nums[i], nums[i + 1] = nums[i + 1], nums[i]
                else:
                    idx1 = next((j for j in range(i - 1, -1, -1) if nums[j] != nums[i + 1]), -1)
                    idx2 = next((j for j in range(i + 2, n) if nums[j] != nums[i]), n)
                    if idx2 < n:
                        nums[i], nums[idx2] = nums[idx2], nums[i]
                    elif idx1 >= 0:
                        nums[i + 1], nums[idx1] = nums[idx1], nums[i + 1]
                    else:
                        return []
                break
        return nums


sol = Solution()
print(sol.rearrangeArray([1, 2, 3, 4, 4, 2, 2], 10))