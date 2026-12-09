"""2301. Match Substring after Replacement"""

"""Problem: https://leetcode.com/problems/match-substring-after-replacement/"""


class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        allowed = {}
        for old, new in mappings:
            allowed.setdefault(old, set()).add(new)

        n, m = len(s), len(sub)
        sets = []
        for c in sub:
            st = set(allowed.get(c, ()))
            st.add(c)
            sets.append(st)

        for i in range(n - m + 1):
            ok = True
            for j in range(m):
                if s[i + j] not in sets[j]:
                    ok = False
                    break
            if ok:
                return True
        return False