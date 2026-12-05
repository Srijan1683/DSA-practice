"""3561. Resulting String After Adjacent Removals"""

"""Problem: https://leetcode.com/problems/resulting-string-after-adjacent-removals/"""


class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for ch in s:
            if stack:
                d = abs(ord(ch) - ord(stack[-1]))
                if d == 1 or d == 25:
                    stack.pop()
                    continue
            stack.append(ch)
        return "".join(stack)