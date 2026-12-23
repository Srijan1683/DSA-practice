"""2262. Total Appeal Of A String"""

"""Problem: https://leetcode.com/problems/total-appeal-of-a-string/description/"""


class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = {}
        cur = total = 0

        for i, ch in enumerate(s):
            cur += i - last.get(ch, -1)
            total += cur
            last[ch] = i

        return total