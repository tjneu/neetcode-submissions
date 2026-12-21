# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        def invertNodes(node):

            if node.left is None and node.right is None:
                return
            elif node.left is None:
                node.left = node.right
                node.right = None
                invertNodes(node.left)
            elif node.right is None:
                node.right = node.left
                node.left = None
                invertNodes(node.right)
            else:
                tmp = node.left
                node.left = node.right
                node.right = tmp
                invertNodes(node.left)
                invertNodes(node.right)

        
        if root:
            invertNodes(root)

        return root

            

            