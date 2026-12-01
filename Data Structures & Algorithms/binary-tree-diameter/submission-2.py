# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        max_dia = 0

        def height(node):
            nonlocal max_dia
            if node:
                left = height(node.left)
                right = height(node.right)
                max_dia = max(max_dia, left + right)

                return 1 + max(left, right)
            return 0

        height(root)
        return max_dia

        