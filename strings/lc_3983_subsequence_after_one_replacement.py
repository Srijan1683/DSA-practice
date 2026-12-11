"""3983. Subsequence After One Replacement"""

"""Problem: https://leetcode.com/problems/subsequence-after-one-replacement/description"""


class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n, m = len(s), len(t)
        INF = m + 1

        pre = [INF] * (n + 1)
        pre[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            pre[i + 1] = j

        suf = [-1] * (n + 1)
        suf[n] = m
        j = m
        for i in range(n - 1, -1, -1):
            j -= 1
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j

        if pre[n] <= m:
            return True
        for i in range(n):
            if pre[i] < suf[i + 1]:
                return True
        return False