#
# @lc app=leetcode id=1357 lang=python3
#
# [1357] Apply Discount Every n Orders
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.cnt = 0
        self.discount = discount
        self.priceMap = {p: price for p, price in zip(products, prices)}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.cnt += 1
        total = sum(self.priceMap[p] * a for p, a in zip(product, amount))
        if self.cnt % self.n == 0:
            total *= (100 - self.discount) / 100
        return total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
# @lc code=end

