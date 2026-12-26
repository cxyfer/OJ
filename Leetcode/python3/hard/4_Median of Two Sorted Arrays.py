#
# @lc app=leetcode id=4 lang=python3
#
# [4] Median of Two Sorted Arrays
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution1:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        m, n = len(nums1), len(nums2)
        k = (m + n + 1) // 2

        # 在兩個排序陣列中找出第 k 小的數字
        def kth_smallest(k: int) -> int:
            def check(x: int) -> bool:
                idx1 = bisect_right(nums1, x)
                idx2 = bisect_right(nums2, x)
                return idx1 + idx2 >= k

            left = min(a[0] for a in (nums1, nums2) if a)
            right = max(a[-1] for a in (nums1, nums2) if a)

            while left <= right:
                mid = (left + right) // 2
                if check(mid):
                    right = mid - 1
                else:
                    left = mid + 1
            return left

        if (m + n) & 1:
            return kth_smallest(k)
        return (kth_smallest(k) + kth_smallest(k + 1)) / 2


class Solution2:
    def findMedianSortedArrays(self, a: List[int], b: List[int]) -> float:
        if len(a) > len(b):
            a, b = b, a

        m, n = len(a), len(b)

        left, right = 0, m - 1
        while left <= right:
            i = (left + right) // 2
            j = (m + n + 1) // 2 - 2 - i
            if a[i] <= b[j + 1]:
                left = i + 1
            else:
                right = i - 1

        i = right
        j = (m + n + 1) // 2 - 2 - i

        al = a[i] if i >= 0 else -inf
        ar = a[i + 1] if i + 1 < m else inf
        bl = b[j] if j >= 0 else -inf
        br = b[j + 1] if j + 1 < n else inf

        return max(al, bl) if (m + n) & 1 else (max(al, bl) + min(ar, br)) / 2


# Solution = Solution1
Solution = Solution2
# @lc code=end

