"""672. Bulb Switcher II"""

"""Problem: https://leetcode.com/problems/bulb-switcher-ii/description/"""


class Solution(object):
    def flipLights(self, n, presses):
        """
        :type n: int
        :type presses: int
        :rtype: int
        """
        n = min(n, 6)
        seen = set()

        for mask in range(16):
            used = bin(mask).count('1')
            if used > presses or (presses - used) % 2 == 1:
                continue

            state = []
            for b in range(1, n + 1):
                flips = 0
                if mask & 1:
                    flips += 1
                if mask & 2 and b % 2 == 0:
                    flips += 1
                if mask & 4 and b % 2 == 1:
                    flips += 1
                if mask & 8 and b % 3 == 1:
                    flips += 1
                state.append(flips % 2)
            seen.add(tuple(state))

        return len(seen)