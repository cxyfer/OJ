#
# @lc app=leetcode id=2301 lang=python3
#
# [2301] Match Substring After Replacement
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution1:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)

        mp = defaultdict(set)
        for old, new in mappings:
            mp[old].add(new)

        for i in range(n - m + 1):
            w = s[i : i + m]
            for src, tgt in zip(sub, w):
                if not (src == tgt or tgt in mp[src]):
                    break
            else:
                return True
        return False

class Solution2:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)

        # 1. 記錄 s 中每個字元出現的位置
        pos = defaultdict(int)
        for i, ch in enumerate(s):
            pos[ch] |= 1 << i

        # 2. 計算 sub 中每個字元在 s 中可匹配的位置遮罩
        mask = {ch: pos[ch] for ch in set(sub)}
        for old, new in mappings:
            if old in mask:
                mask[old] |= pos[new]

        # 3. 計算 ans[i] 表示 s[i:i+m] 是否可以匹配 sub
        ans = (1 << (n - m + 1)) - 1
        for j, ch in enumerate(sub):
            ans &= mask[ch] >> j
            if ans == 0:
                return False
        return True

# Solution = Solution1
Solution = Solution2
# @lc code=end

