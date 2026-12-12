#
# @lc app=leetcode id=3734 lang=python3
#
# [3734] Lexicographically Smallest Palindromic Permutation Greater Than Target
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        cnt = Counter(s)
        mid = ""
        left = Counter()
        for ch, c in cnt.items():
            if c & 1:
                if mid:
                    return ""
                mid = ch
            left[ch] = c // 2

        m = len(s) // 2

        # 先看能不能構造出 target 的前半，之後從後往前檢查能不能增大某位
        end = 0
        while end < m and left[target[end]] > 0:
            left[target[end]] -= 1
            end += 1

        if end == m:
            half = target[:m]
            ans = half + mid + half[::-1]
            if ans > target:
                return ans

        for i in range(min(end, m - 1), -1, -1):
            if i < end:
                left[target[i]] += 1
            for ch in ascii_lowercase:
                if ch <= target[i]:
                    continue
                if left[ch] > 0:
                    left[ch] -= 1
                    rest = "".join(c * left[c] for c in sorted(left))
                    half = target[:i] + ch + rest
                    return half + mid + half[::-1]

        return ""
# @lc code=end

