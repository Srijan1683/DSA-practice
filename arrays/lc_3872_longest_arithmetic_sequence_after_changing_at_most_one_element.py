"""3872. Longest Arithmetic Sequence After Changing At Most One Element"""

"""Problem: https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/description/"""


class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        L = [1] * n
        R = [1] * n
        L[1] = 2
        R[n-2] = 2

        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1
            else:
                L[i] = 2

        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1
            else:
                R[i] = 2

        res = max(L)

        for i in range(n):
            if i > 0:
                res = max(res, L[i-1] + 1)
            if i < n-1:
                res = max(res, R[i+1] + 1)

            if 0 < i < n-1 and (nums[i+1] - nums[i-1]) % 2 == 0:
                d = (nums[i+1] - nums[i-1]) // 2
                left = L[i-1] if i-1 >= 1 and nums[i-1] - nums[i-2] == d else 1
                right = R[i+1] if i+1 <= n-2 and nums[i+2] - nums[i+1] == d else 1
                res = max(res, left + 1 + right)

        return res