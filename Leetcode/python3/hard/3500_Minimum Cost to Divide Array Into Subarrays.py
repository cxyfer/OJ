#
# @lc app=leetcode id=3500 lang=python3
#
# [3500] Minimum Cost to Divide Array Into Subarrays
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
  (s1[x + 1] + c * j) * (s2[x + 1] - s2[i])
= s1[x + 1] * (s2[x + 1] - s2[i]) + c * j * (s2[x + 1] - s2[i])

考慮 j * (s2[x + 1] - s2[i])
假設有三段 A, B, C，則其總貢獻為 A + 2 * B + 3 * C = (A + B + C) + (B + C) + (C)
故可以將其表示成後綴和

- CF1175D: Array Splitting
- GYM105385F: Divide the Sequence（2024 山东省赛）
"""
# @lc code=start
class Vec:
    __slots__ = "x", "y"

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __add__(self, b: "Vec") -> "Vec":
        return Vec(self.x + b.x, self.y + b.y)

    def __sub__(self, b: "Vec") -> "Vec":
        return Vec(self.x - b.x, self.y - b.y)

    def det(self, b: "Vec") -> int:
        return self.x * b.y - self.y * b.x

    def dot(self, b: "Vec") -> int:
        return self.x * b.x + self.y * b.y


class ConvexHull:
    """
    mode='min'：維護下凸包，查詢 min p·v
    mode='max'：維護上凸包，查詢 max p·v

    注意：
    - add() 的點需要依 x 遞增加入。
    - query() 不要求查詢向量單調，使用二分搜尋。
    """

    def __init__(self, mode: str = "min"):
        assert mode in ("min", "max")
        self.mode = mode
        self.hull = []

    def _bad(self, a: Vec, b: Vec, c: Vec) -> bool:
        cross = (b - a).det(c - b)

        if self.mode == "min":
            return cross <= 0
        else:
            return cross >= 0

    def add(self, v: Vec) -> None:
        hull = self.hull

        if hull and hull[-1].x == v.x:
            if self.mode == "min":
                if hull[-1].y <= v.y:
                    return
            else:
                if hull[-1].y >= v.y:
                    return
            hull.pop()

        while len(hull) >= 2 and self._bad(hull[-2], hull[-1], v):
            hull.pop()

        hull.append(v)

    def query(self, p: Vec) -> int:
        hull = self.hull

        left, right = 0, len(hull) - 2
        while left <= right:
            mid = (left + right) // 2
            curr = p.dot(hull[mid])
            nxxt = p.dot(hull[mid + 1])

            if self.mode == "min":
                if curr >= nxxt:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                if curr <= nxxt:
                    left = mid + 1
                else:
                    right = mid - 1

        return p.dot(hull[left])


class ConvexHullMono:
    """
    mode='min'：維護下凸包，查詢 min p·v
    mode='max'：維護上凸包，查詢 max p·v

    注意：
    - add() 的點需要依 x 遞增加入。
    - query() 要求查詢斜率單調，使用單調佇列均攤 O(1) 查詢。
    """

    def __init__(self, mode: str = "min"):
        assert mode in ("min", "max")
        self.mode = mode
        self.hull = deque()

    def _bad(self, a: Vec, b: Vec, c: Vec) -> bool:
        cross = (b - a).det(c - b)

        if self.mode == "min":
            return cross <= 0
        else:
            return cross >= 0

    def _should_pop_front(self, p: Vec, a: Vec, b: Vec) -> bool:
        va = p.dot(a)
        vb = p.dot(b)

        if self.mode == "min":
            return va >= vb
        else:
            return va <= vb

    def add(self, v: Vec) -> None:
        hull = self.hull

        if hull and hull[-1].x == v.x:
            if self.mode == "min":
                if hull[-1].y <= v.y:
                    return
            else:
                if hull[-1].y >= v.y:
                    return
            hull.pop()

        while len(hull) >= 2 and self._bad(hull[-2], hull[-1], v):
            hull.pop()

        hull.append(v)

    def query(self, p: Vec) -> int:
        hull = self.hull

        while len(hull) >= 2 and self._should_pop_front(p, hull[0], hull[1]):
            hull.popleft()

        return p.dot(hull[0])


class Solution1:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pn = [0] * (n + 1)
        pc = [0] * (n + 1)

        for i, (x, c) in enumerate(zip(nums, cost), 1):
            pn[i] = pn[i - 1] + x
            pc[i] = pc[i - 1] + c

        inf = 10**30

        # dp_prev[i]：前 i 個元素分成 j - 1 段的最小成本
        dp_prev = [inf] * (n + 1)

        # 初始化：分成 1 段
        for i in range(1, n + 1):
            dp_prev[i] = (pn[i] + k) * pc[i]

        ans = dp_prev[n]

        # 枚舉段數 j
        for j in range(2, n + 1):
            hull = ConvexHull("min")
            dp_cur = [inf] * (n + 1)

            for i in range(j, n + 1):
                # 加入轉移來源 t = i - 1
                # 最後一段是 [t + 1, i]
                t = i - 1
                hull.add(Vec(pc[t], dp_prev[t]))

                x = pn[i] + k * j

                # min_t { dp_prev[t] - x * pc[t] }
                best = hull.query(Vec(-x, 1))

                # dp_cur[i] = x * pc[i] + best
                dp_cur[i] = x * pc[i] + best

            ans = min(ans, dp_cur[n])
            dp_prev = dp_cur

        return ans

class Solution2:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        sumNum = list(accumulate(nums, initial=0))
        sumCost = list(accumulate(cost, initial=0))

        @cache
        def dfs(i: int) -> int:
            if i == n:
                return 0
            res = float('inf')
            for j in range(i, n):
                res = min(res, dfs(j + 1) + sumNum[j + 1] * (sumCost[j + 1] - sumCost[i]) + k * (sumCost[n] - sumCost[i]))
            return res
        return dfs(0)

class Solution3:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        sumNum = list(accumulate(nums, initial=0))
        sumCost = list(accumulate(cost, initial=0))
        totalCost = sumCost[n]

        cht = ConvexHullMono("min")
        cht.add(Vec(0, 0))

        f = 0
        for i in range(1, n + 1):
            x = sumNum[i] + k
            best = cht.query(Vec(-x, 1))
            f = sumNum[i] * sumCost[i] + k * totalCost + best
            cht.add(Vec(sumCost[i], f))

        return f

fmin = lambda a, b: a if a < b else b

# 決策單調性優化DP，但 Python 會 TLE，需要 C++ 實現才能通過。
class Solution4:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        s1 = list(accumulate(nums, initial=0))
        s2 = list(accumulate(cost, initial=0))

        f = [float('inf')] * (n + 1)
        nf = [float('inf')] * (n + 1)
        f[0] = 0

        def get_cost(l: int, r: int, i: int) -> int:  # cost of [l, r)
            return (s1[r] + k * i) * (s2[r] - s2[l])

        def solve(l: int, r: int, opt_l: int, opt_r: int, i: int):
            if l > r:
                return
            mid = (l + r) // 2
            best_val = float('inf')
            opt = -1
            for p in range(opt_l, fmin(opt_r, mid - 1) + 1):
                v = f[p] + get_cost(p, mid, i)
                if v < best_val:
                    best_val = v
                    opt = p
            nf[mid] = best_val
            solve(l, mid - 1, opt_l, opt, i)
            solve(mid + 1, r, opt, opt_r, i)

        ans = float('inf')
        for i in range(1, n + 1):
            solve(i, n, i - 1, n - 1, i)
            ans = fmin(ans, nf[n])
            f = nf[:]
        return ans

# Solution = Solution1
# Solution = Solution2
Solution = Solution3
# Solution = Solution4
# @lc code=end

sol = Solution()
print(sol.minimumCost([3,1,4], [4,6,6], 1))  # 110
print(sol.minimumCost([4,8,5,1,14,2,2,12,1], [7,2,8,4,2,2,1,1,2], 7))  # 985