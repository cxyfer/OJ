#
# @lc app=leetcode id=672 lang=python3
#
# [672] Bulb Switcher II
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. 對於每種按鈕，只需要考慮其按壓次數的奇偶性，因此做最多 2^4 次模擬即可。
2. 又因為燈泡 i 的狀態和燈泡 i + 6 的狀態是相同的，因此只需要考慮前 6 個燈泡的狀態與哪些按鈕有關即可。
   小優化：6k + 3 和 6k + 5 的狀態相同；6k + 2 和 6k + 6 的狀態相同，因此可以只考慮前 4 個燈泡的狀態。
3. 數學 + 分類討論，見筆記
"""
# @lc code=start
class Solution1:
    def flipLights(self, n: int, presses: int) -> int:
        U = (1 << n) - 1
        vis = set()
        for msk in range(1 << 4):
            c = msk.bit_count()
            if c > presses or (presses - c) & 1:
                continue
            s = U  # 初始狀態為全亮
            if msk & 1:
                s ^= U
            if (msk >> 1) & 1:  # 1-based 偶數
                s ^= sum(1 << i for i in range(1, n, 2))
            if (msk >> 2) & 1:  # 1-based 奇數
                s ^= sum(1 << i for i in range(0, n, 2))
            if (msk >> 3) & 1:  # 1-based 3k+1
                s ^= sum(1 << i for i in range(0, n, 3))
            vis.add(s)
        return len(vis)


class Solution2:
    def flipLights(self, n: int, presses: int) -> int:
        vis = set()
        for msk in range(1 << 4):
            c = msk.bit_count()
            if c > presses or (presses - c) & 1:
                continue
            status = [(msk >> i) & 1 for i in range(4)]
            s = status[0] ^ status[2] ^ status[3]
            if n >= 2:
                s |= (status[0] ^ status[1]) << 1
            if n >= 3:
                s |= (status[0] ^ status[2]) << 2
            # if n >= 4:  # s4 = s1 ^ s2 ^ s3
            #     s |= (status[0] ^ status[1] ^ status[3]) << 3
            vis.add(s)
        return len(vis)


class Solution3:
    def flipLights(self, n: int, k: int) -> int:
        if k == 0:
            return 1
        if n == 1:
            return 2
        elif n == 2:
            return 3 if k == 1 else 4
        else:
            return 4 if k == 1 else (7 if k == 2 else 8)


# Solution = Solution1
# Solution = Solution2
Solution = Solution3
# @lc code=end

