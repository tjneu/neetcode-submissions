# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        max_so_far = 0

        def dfs(node):
            nonlocal max_so_far
            if node.left is None and node.right is None:
                return 0

            left, right = 0, 0
            if node.left:
                left = dfs(node.left) + 1
            if node.right:
                right = dfs(node.right) + 1

            max_so_far = max(max_so_far, left + right)
            return max(left,right)

        dfs(root)
        return max_so_far