# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        result = 0

        def dfs(node, pathMax):
            nonlocal result

            if not node:
                return

            if node.val >= pathMax:
                result += 1

            pathMax = max(pathMax, node.val)
            # print(node.val, pathMax, result)

            dfs(node.left, pathMax)
            dfs(node.right, pathMax)

        dfs(root, root.val)
            
        return result