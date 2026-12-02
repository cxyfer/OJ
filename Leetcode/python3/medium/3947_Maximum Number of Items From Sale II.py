#
# @lc app=leetcode id=3947 lang=python3
#
# [3947] Maximum Number of Items From Sale II
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        # 1. 計算每個因數的倍數個數，由調和級數的性質可知複雜度為 O(n log n)
        U = max(factor for factor, _ in items)
        cnt = [0] * (U + 1)
        for factor, _ in items:
            cnt[factor] += 1
        for i in range(1, U + 1):
            if cnt[i] == 0:
                continue
            for j in range(i * 2, U + 1, i):  # 枚舉 i 的倍數 j
                cnt[i] += cnt[j]

        # 2. 貪心：先購買划算的買一送一商品，剩下的預算就直接買最便宜的商品
        ans = 0
        items.sort(key=lambda x: x[1])
        min_price = items[0][1]
        for factor, price in items:
            if price > min_price * 2:  # 不如直接買最便宜的商品
                break
            k = min(cnt[factor] - 1, budget // price)  # 可以購買的數量
            budget -= k * price
            ans += k * 2
        ans += budget // min_price
        return ans
# @lc code=end

