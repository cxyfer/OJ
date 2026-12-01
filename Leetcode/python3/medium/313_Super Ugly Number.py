#
# @lc app=leetcode id=313 lang=python3
#
# [313] Super Ugly Number
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution1:
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:
        m = len(primes)
        p = [0] * m  # Pointers
        cur = [1] * m
        nums = []
        for _ in range(n):
            ugly = min(cur)
            nums.append(ugly)
            for i, prime in enumerate(primes):
                if ugly == cur[i]:
                    cur[i] = nums[p[i]] * prime
                    p[i] += 1
        return nums[n - 1]


class Solution2:
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:
        vis = set()
        hp = [1]
        for _ in range(n):
            ugly = heappop(hp)
            for prime in primes:
                new_ugly = ugly * prime
                if new_ugly not in vis:
                    vis.add(new_ugly)
                    heappush(hp, new_ugly)
        return ugly


Solution = Solution1
# Solution = Solution2
# @lc code=end

