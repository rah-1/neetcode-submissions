# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        max_depth = 0
        def seek(node, depth):
            nonlocal max_depth
            if node:
                max_depth = max(max_depth, depth + 1)
                seek(node.left, depth + 1)
                seek(node.right, depth + 1)

        seek(root, 0)
        return max_depth
        