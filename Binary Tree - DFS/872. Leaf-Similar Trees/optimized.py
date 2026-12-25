# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        def next_leaf(stack):
            while stack:
                node = stack.pop()
                if not node.left and not node.right:
                    return node.val
                if node.right:
                    stack.append(node.right)
                if node.left:
                    stack.append(node.left)
            return None
        s1 = [root1] if root1 else []
        s2 = [root2] if root2 else []
        while s1 or s2:
            if next_leaf(s1) != next_leaf(s2):
                return False
        return True
        
