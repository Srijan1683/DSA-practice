"""2256. Minimum Average Difference"""

"""Problem: https://leetcode.com/problems/minimum-average-difference/description/"""


class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total = sum(nums)
        left = 0
        best = None
        ans = 0
        for i in range(n):
            left += nums[i]
            left_avg = left // (i + 1)
            if i == n - 1:
                right_avg = 0
            else:
                right_avg = (total - left) // (n - i - 1)
            diff = abs(left_avg - right_avg)
            if diff == 0:
                return i
            if best is None or diff < best:
                best = diff
                ans = i
        return ans