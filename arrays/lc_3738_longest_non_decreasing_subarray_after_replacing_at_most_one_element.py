"""3738. Longest Non-Decreasing Subarray After Replacing At Most One Element"""

"""Problem: https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/description/"""


class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        res = max(left)

        for i in range(n):
            l = left[i - 1] if i > 0 else 0
            r = right[i + 1] if i < n - 1 else 0

            if 0 < i < n - 1 and nums[i - 1] > nums[i + 1]:
                cand = max(l, r) + 1
            else:
                cand = l + 1 + r

            res = max(res, cand)

        return res