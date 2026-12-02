#
# @lc app=leetcode id=3946 lang=python3
#
# [3946] Maximum Number of Items From Sale I
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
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
# @lc code=end

