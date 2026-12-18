#
# @lc app=leetcode id=3872 lang=python3
#
# [3872] Longest Arithmetic Sequence After Changing At Most One Element
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. 差分分組 + 端點延伸
2. 前後綴分解
3. 分組循環
4. 狀態機 DP（遞推）

Similar:
- 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element
- 413. Arithmetic Slices
- 3830. Longest Alternating Subarray After Removing At Most One Element
"""
# @lc code=start
class Solution1:
    """方法一：差分分組 + 端點延伸"""
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        segs = []
        tot = 0
        for d, grp in groupby(y - x for x, y in pairwise(nums)):
            ln = sum(1 for _ in grp)
            segs.append((d, tot, tot + ln))
            tot += ln

        ans = max(e - s + 2 for _, s, e in segs)
        if ans >= n:
            return n

        m = len(segs)
        for i, (d, s, e) in enumerate(segs):
            # 改 s - 1：檢查能否讓 [s-2, s] 成為等差數列，並進一步連通 segs[i - 3]
            if s >= 2 and nums[s] - nums[s - 2] == d * 2:
                ans = max(ans, e - s + 3)
                # 檢查是否可以繼續延伸到 s-3 所屬的 seg (必為 segs[i - 3])
                if i >= 3:
                    pd, ps, pe = segs[i - 3]
                    if pe == s - 2 and pd == d:
                        ans = max(ans, e - ps + 1)

            # 改 e + 1：檢查能否讓 [e, e+2] 成為等差數列
            if e + 2 < n and nums[e + 2] - nums[e] == d * 2:
                ans = max(ans, e - s + 3)
                # 檢查是否可以繼續延伸到 e+3 所屬的 seg (必為 segs[i + 3])
                if i + 3 < m:
                    nd, ns, ne = segs[i + 3]
                    if ns == e + 2 and nd == d:
                        ans = max(ans, ne - s + 1)

        return ans


class Solution2:
    """方法二：前後綴分解"""
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        pre = [2] * n
        pre[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                pre[i] = pre[i - 1] + 1

        suf = [2] * n
        suf[-1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                suf[i] = suf[i + 1] + 1

        ans = min(n, max(pre) + 1)
        if ans == n:
            return n

        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]
            if diff & 1:
                continue
            d = diff // 2
            left = pre[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
            right = suf[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
            ans = max(ans, left + 1 + right)
        return ans


class Solution3:
    """方法三：分組循環"""
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        i = 0
        while i < n - 1:
            l = i
            d = nums[i + 1] - nums[i]
            i += 1
            while i + 1 < n and nums[i + 1] - nums[i] == d:
                i += 1
            r = i  # 極長等差區段 [l, r]

            # 嘗試修改左端外側 nums[l - 1]
            if l >= 2 and nums[l] - nums[l - 2] == d * 2:
                ans = max(ans, r - l + 3)  # 連上 nums[l - 2]，區段 [l - 2, r]
            else:
                ans = max(ans, min(n, r - l + 2))

            # 嘗試修改右端外側 nums[r + 1] 並繼續向右延伸
            if r + 2 < n and nums[r + 2] - nums[r] == d * 2:
                j = r + 2
                while j + 1 < n and nums[j + 1] - nums[j] == d:
                    j += 1
                ans = max(ans, j - l + 1)  # 區段 [l, j]
            elif r + 1 < n:
                ans = max(ans, r - l + 2)  # 區段 [l, r + 1]
        return ans



class Solution4:
    """方法四：狀態機 DP（遞推）"""
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        # f[i][0]: 以 i 結尾、未替換任何元素的最長等差子陣列長度
        # f[i][1]: 以 i 結尾、替換位置 <= i - 2 的最長等差子陣列長度
        # f[i][2]: 以 i 結尾、nums[i] 被替換的最長等差子陣列長度
        # f[i][3]: 以 i 結尾、nums[i - 1] 被替換的最長等差子陣列長度
        f = [[2, 2, 2, 2] for _ in range(n)]
        f[0] = [1, 1, 1, 1]
        ans = 2

        for i in range(2, n):
            d = nums[i] - nums[i - 1]
            # 狀態 0：未替換
            if nums[i - 1] - nums[i - 2] == d:
                f[i][0] = f[i - 1][0] + 1

            # 狀態 1：替換位置 <= i - 2（至少可替換 nums[i - 2] 得長度 3）
            f[i][1] = 3
            if i >= 3 and nums[i - 1] - nums[i - 3] == d * 2:
                f[i][1] = max(f[i][1], f[i - 1][3] + 1)
            if nums[i - 1] - nums[i - 2] == d:
                f[i][1] = max(f[i][1], f[i - 1][1] + 1)

            # 狀態 2：替換 nums[i]
            f[i][2] = f[i - 1][0] + 1

            # 狀態 3：替換 nums[i - 1]
            diff2 = nums[i] - nums[i - 2]
            if diff2 % 2 == 0:
                f[i][3] = 3
                if i >= 3 and nums[i - 2] - nums[i - 3] == diff2 // 2:
                    f[i][3] = f[i - 2][0] + 2

            ans = max(ans, f[i][0], f[i][1], f[i][2], f[i][3])
        return ans


# Solution = Solution1
# Solution = Solution2
# Solution = Solution3
Solution = Solution4
# @lc code=end

sol = Solution()
print(sol.longestArithmetic([9,7,5,10,1]))  # 5
print(sol.longestArithmetic([1,2,6,7]))  # 3
print(sol.longestArithmetic([9,7,5,10,1,-1,-3]))  # 7
print(sol.longestArithmetic([79734,13414,52866,11223,46264,42963]))  # 4
print(sol.longestArithmetic([45318,41616,88168,34212,96417,26808,23106,67752,15702]))  # 4
