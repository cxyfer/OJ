#
# @lc app=leetcode id=3738 lang=python3
#
# [3738] Longest Non-Decreasing Subarray After Replacing at Most One Element
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. 前後綴分解
2. 分組循環
3. 狀態機DP

Similar: 
- 3872. Longest Arithmetic Sequence After Changing At Most One Element
- 3830. Longest Alternating Subarray After Removing At Most One Element
- 4127. Maximum Billboard Revenue
"""
# @lc code=start
class Solution1:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        groups = []
        i = 0
        while i < n:
            st = i
            while i + 1 < n and nums[i] <= nums[i + 1]:
                i += 1
            groups.append((st, i))
            i += 1
        ans = min(n, max(r - l + 2 for l, r in groups))

        L = [0] * n
        R = [0] * n
        for l, r in groups:
            for i in range(l, r + 1):
                L[i] = l
                R[i] = r
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, R[i + 1] - L[i - 1] + 1)
        return ans


class Solution2:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        pre = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                pre[i] = pre[i - 1] + 1

        suf = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suf[i] = suf[i + 1] + 1

        ans = min(n, max(pre) + 1)
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pre[i - 1] + 1 + suf[i + 1])
        return ans


class Solution2b:
    """前後綴分解（滾動變數省去 pre 陣列）"""
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1

        suf = [0] * n
        suf[-1] = 1
        ans = 2
        for i in range(n - 2, 0, -1):
            if nums[i] <= nums[i + 1]:
                suf[i] = suf[i + 1] + 1
                ans = max(ans, suf[i] + 1)  # 把 nums[i-1] 拼在 suf[i] 前面
            else:
                suf[i] = 1

        pre = 1
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pre + 1 + suf[i + 1])  # 替換 nums[i]
            if nums[i - 1] <= nums[i]:
                pre += 1
                ans = max(ans, pre + 1)  # 把 nums[i+1] 拼在 pre 後面
            else:
                pre = 1
        return ans


class Solution3:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = pre_len = i = 0
        while i < n:
            st = i
            while i + 1 < n and nums[i] <= nums[i + 1]:
                i += 1
            cur = i - st + 1
            ans = max(ans, min(n, cur + 1))
            if st > 0 and ((pre_len == 1 or nums[st - 2] <= nums[st]) or (cur == 1 or nums[st - 1] <= nums[st + 1])):
                ans = max(ans, pre_len + cur)
            pre_len = cur
            i += 1
        return ans


class Solution4:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        # f[i][0]: 以 i 結尾、未修改任何元素的最長長度
        # f[i][1]: 以 i 結尾、修改過某個 < i 的元素（nums[i] 未修改）的最長長度
        f = [[0, 0] for _ in range(n)]
        f[0][0] = 1
        ans = 2
        for i in range(1, n):
            f[i][0] = f[i - 1][0] + 1 if nums[i - 1] <= nums[i] else 1
            f[i][1] = 2  # 將 nums[i - 1] 改為 nums[i]，形成子陣列 [i - 1, i]
            if nums[i - 1] <= nums[i]:
                f[i][1] = max(f[i][1], f[i - 1][1] + 1)
            if i >= 2 and nums[i - 2] <= nums[i]:
                f[i][1] = max(f[i][1], f[i - 2][0] + 2)
            ans = max(ans, f[i][0], f[i][1], f[i - 1][0] + 1)
        return ans


class Solution4b:
    """狀態機 DP（O(1) 空間優化）"""
    def longestSubarray(self, nums: List[int]) -> int:
        pre0, f0, f1 = 0, 1, 1
        ans = 1  # 以 nums[0] 結尾的子陣列長度
        for i in range(1, len(nums)):
            tmp = f0
            if nums[i - 1] <= nums[i]:
                f0 += 1
                f1 += 1
            else:
                f0 = 1
                f1 = 0  # 清除舊資料

            if i >= 2 and nums[i - 2] <= nums[i]:
                f1 = max(f1, pre0 + 2)
            else:
                f1 = max(f1, 2)

            ans = max(ans, tmp + 1, f1)
            pre0 = tmp
        return ans


# Solution = Solution1
# Solution = Solution2
# Solution = Solution2b
# Solution = Solution3
# Solution = Solution4
Solution = Solution4b
# @lc code=end
sol = Solution()
print(sol.longestSubarray([1,2,3,1,2]))  # 4