"""319. Bulb Switcher"""

"""Problem: https://leetcode.com/problems/bulb-switcher/description/"""


class Solution(object):
    def bulbSwitch(self, n):
        """
        :type n: int
        :rtype: int
        """
        return int(n ** 0.5)
        """
        (Brute Force for understanding)
        bulbs = [False] * (n + 1)
        for i in range(1, n + 1):
            for j in range(i, n + 1, i):
                bulbs[j] = not bulbs[j]
        return sum(bulbs)
        """