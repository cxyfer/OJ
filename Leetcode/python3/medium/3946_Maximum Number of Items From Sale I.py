#
# @lc app=leetcode id=3946 lang=python3
#
# [3946] Maximum Number of Items From Sale I
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution1:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        # 先考慮只買一份的情況，計算買一份會得到幾個免費副本
        # 則問題可以轉化為 0-1 背包問題，背包容量為 budget，物品重量為 price，物品價值為 copies
        # 計算完後可以枚舉花費金額 v 時可以獲得的最多物品數量，如果還有剩餘的錢就買最便宜的

        f = [0] * (budget + 1)
        for i, (factor_i, price) in enumerate(items):
            copies = 1
            for j, (factor_j, _) in enumerate(items):
                if i != j and factor_j % factor_i == 0:
                    copies += 1

            for j in range(budget, price - 1, -1):
                f[j] = max(f[j], f[j - price] + copies)

        mn = min(price for _, price in items)
        return max(f[v] + (budget - v) // mn for v in range(budget + 1))


class Solution2:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        # 1. 利用調和級數枚舉倍數，計算每個因數對應的倍數總數（已包含自己）
        U = max(factor for factor, _ in items)
        cnt = [0] * (U + 1)
        for factor, _ in items:
            cnt[factor] += 1
        for i in range(1, U + 1):
            if cnt[i] == 0:
                continue
            for j in range(i * 2, U + 1, i):  # 枚舉 i 的倍數 j
                cnt[i] += cnt[j]

        # 2. 0-1 背包計算首購組合，剩餘預算全買最便宜的商品
        f = [0] * (budget + 1)
        for factor, price in items:
            copies = cnt[factor]
            for j in range(budget, price - 1, -1):
                f[j] = max(f[j], f[j - price] + copies)

        mn = min(price for _, price in items)
        return max(f[v] + (budget - v) // mn for v in range(budget + 1))


# Solution = Solution1
Solution = Solution2
# @lc code=end

