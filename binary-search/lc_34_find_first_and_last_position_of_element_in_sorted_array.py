"""34. Find First And Last Position Of Element In Sorted Array"""

"""Problem: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/description/"""


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        first = -1
        last = -1

        low = 0
        high = len(nums) - 1

        while low <= high:
            mid = (low + high)//2
            if nums[mid] == target:
                first = mid
                high = mid - 1
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1

        low = 0
        high = len(nums) - 1

        while low <= high:
            mid = (low + high)//2
            if nums[mid] == target:
                last = mid
                low = mid + 1
            elif nums[mid] > target:
                high = mid - 1
            else:
                low = mid + 1

        return [first, last]
            