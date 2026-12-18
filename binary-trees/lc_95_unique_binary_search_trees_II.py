"""95. Unique Binary Search Trees II"""

"""Problem: https://leetcode.com/problems/unique-binary-search-trees-ii/description/"""


# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution(object):
    def generateTrees(self, n):
        """
        :type n: int
        :rtype: List[Optional[TreeNode]]
        """
        def build(low, high):
            if low > high:
                return [None]

            trees = []
            for root_val in range(low, high+1):
                left_trees = build(low, root_val-1)
                right_trees = build(root_val+1, high)

                for left in left_trees:
                    for right in right_trees:
                        trees.append(TreeNode(root_val, left, right))

            return trees

        return build(1,n)