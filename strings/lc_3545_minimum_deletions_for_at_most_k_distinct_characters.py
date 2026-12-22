"""3545. Minimum Deletions For At Least K Distinct Characters"""

"""Problem: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/description"""


from collections import Counter
class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = sorted(Counter(s).values())
        extra = len(freq) - k
        
        if extra <= 0:
            return 0
        
        return sum(freq[:extra])