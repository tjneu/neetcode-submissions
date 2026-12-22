# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        heightdiff = 0

        def dfs(node):
            nonlocal heightdiff
            # if node.right is None and node.left is None:
            if not node:
                return 0

            left, right = 0, 0
            if node.left:
                left = dfs(node.left) + 1
            if node.right:
                right = dfs(node.right) + 1

            heightdiff = max(heightdiff, abs(right - left))
            return max(left, right)

        dfs(root)

        if heightdiff > 1:
            return False

        return True