# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        if not root:
            return 0

        good = 0

        def dfs(node, mx):
            nonlocal good
            if node: 
                if node.val >= mx:
                    good += 1
                    mx = max(mx, node.val)
                dfs(node.left, mx)
                dfs(node.right, mx)

        dfs(root, root.val)
        return good


        