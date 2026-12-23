# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        queue = [root]
        level = 1
        max_sum = float('-inf')
        best_level = 1
        while queue:
            curr_sum = 0
            next_level = []
            for node in queue:
                curr_sum += node.val
                if node.left:
                    next_level.append(node.left)
                if node.right:
                    next_level.append(node.right)
            if curr_sum > max_sum:
                max_sum = curr_sum
                best_level = level
            queue = next_level
            level += 1
        return best_level
