# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        
        def dfs(node, subNode):

            if not node and not subNode:
                return True
            
            if not node or not subNode:
                return False

            if node.val == subNode.val:
                return dfs(node.left, subNode.left) and dfs(node.right, subNode.right)
            return False


        queue = deque([root])
        while queue:

            node = queue.popleft()
            if node.val == subRoot.val and dfs(node, subRoot):
                return True
            else:
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return False

            
            