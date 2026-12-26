# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        result = []
        if root is None:
            return result

        def helpLevelOrder(node):

            queue = []
            queue.append(node)

            while len(queue) > 0:
                new_queue = []
                slate = []
                for node in queue:
                    slate.append(node.val)
                    if node.left is not None:
                        new_queue.append(node.left)
                    if node.right is not None:
                        new_queue.append(node.right)
                
                result.append(slate[:])
                queue = new_queue
                # print(result)

        helpLevelOrder(root)
        return result