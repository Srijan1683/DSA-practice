"""2295. Replace Elements In An Array"""

"""Problem: https://leetcode.com/problems/replace-elements-in-an-array/"""


class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        pos = {}
        for i, x in enumerate(nums):
            pos[x] = i
        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i
        return nums