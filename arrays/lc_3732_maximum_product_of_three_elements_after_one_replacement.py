"""3732. Maximum Product of Three Elements After One Replacement"""

"""Problem: https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/description/"""


class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        M = 10 ** 5
        s = sorted(nums)
        n = len(s)

        idx = sorted(set(range(min(3, n))) | set(range(max(0, n - 3), n)))
        vals = [s[i] for i in idx]

        best = 0
        for a in range(len(vals)):
            for b in range(a + 1, len(vals)):
                best = max(best, M * abs(vals[a] * vals[b]))

        if n >= 4:
            best = max(best, s[-1] * s[-2] * s[-3], s[0] * s[1] * s[-1])

        return best