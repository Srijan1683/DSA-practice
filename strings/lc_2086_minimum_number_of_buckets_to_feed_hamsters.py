"""2086. Minimum Number of Food Buckets to Feed the Hamsters"""

"""Problem: https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/"""


class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        s = list(hamsters)
        n = len(s)
        count = 0
        for i in range(n):
            if s[i] != 'H':
                continue
            if i > 0 and s[i - 1] == 'B':
                continue
            if i + 1 < n and s[i + 1] == '.':
                s[i + 1] = 'B'
                count += 1
            elif i > 0 and s[i - 1] == '.':
                s[i - 1] = 'B'
                count += 1
            else:
                return -1
        return count