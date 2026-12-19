"""1961. Check If String Is A Prefix Of Array"""

"""Problem: https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/description/"""


class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        built = ""
        for w in words:
            built += w
            if built == s:
                return True
            if len(built) >= len(s):
                return False
        return False