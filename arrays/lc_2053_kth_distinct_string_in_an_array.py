"""2053. Kth Distinct String In An Array"""

"""Problem: https://leetcode.com/problems/kth-distinct-string-in-an-array/description/"""


from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)
        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""