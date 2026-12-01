# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        ct = 1
        res = 0

        def inorder(node):
            nonlocal ct
            nonlocal res

            if node:    
                inorder(node.left)
                if ct == k:
                    res = node.val
                ct += 1
                inorder(node.right)

        inorder(root)
        return res




        