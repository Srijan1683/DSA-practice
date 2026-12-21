"""99. Recover Binary Search Tree"""

"""Problem: https://leetcode.com/problems/recover-binary-search-tree/description/"""


# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def recoverTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: None Do not return anything, modify root in-place instead.
        """
        first = second = prev = None
        stack = []
        node = root

        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()

            if prev and prev.val > node.val:
                if not first:
                    first = prev
                second = node
            prev = node
            node = node.right

        first.val, second.val = second.val, first.val