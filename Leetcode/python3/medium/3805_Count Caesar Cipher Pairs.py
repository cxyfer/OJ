#
# @lc app=leetcode id=3805 lang=python3
#
# [3805] Count Caesar Cipher Pairs
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
# 枚舉右維護左

賽時是用 Base 26 的數字表示每個字母，雖然能過但有 BigInt 的效能問題，
且可能不適用其他語言，不過其實用字串就可以了。

Note: 可以在筆記中說明一下 hash(str) 的方法，以及正確性
"""
# @lc code=start
class Solution:
    def countPairs(self, words: List[str]) -> int:
        ans = 0
        mp = defaultdict(int)
        for word in words:
            lst = [chr((ord(b) - ord(a)) % 26) for a, b in pairwise(word)]
            t = "".join(lst)
            ans += mp[t]
            mp[t] += 1
        return ans
# @lc code=end

