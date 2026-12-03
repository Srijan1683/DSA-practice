"""1202. Smallest String with Swaps"""

"""Problem: https://leetcode.com/problems/smallest-string-with-swaps/"""


from collections import defaultdict
class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = list(s)
        for idx in groups.values():
            chars = sorted(s[i] for i in idx)
            for i, ch in zip(idx, chars):
                res[i] = ch

        return "".join(res)