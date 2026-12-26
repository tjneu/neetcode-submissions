# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        if root is None:
            return True  

        def isValidBSTHelper(node):  

            if not node:
                return True, float("inf"), float("-inf")

            left_valid, lmin, lmax = isValidBSTHelper(node.left)
            right_valid, rmin, rmax = isValidBSTHelper(node.right)

            if lmax < node.val and node.val < rmin and left_valid and right_valid:
                return True, min(lmin, node.val), max(rmax, node.val)
            else:
                return False, 0, 0

        result, amin, amax = isValidBSTHelper(root) 
        return result
