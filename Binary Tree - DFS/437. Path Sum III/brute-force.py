# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        if not root:
            return 0
        def count_from_node(node, curr_sum):
            if not node:
                return 0
            curr_sum += node.val
            count = 1 if curr_sum == targetSum else 0
            count += count_from_node(node.left, curr_sum)
            count += count_from_node(node.right, curr_sum)
            return count
        total = count_from_node(root, 0)
        total += self.pathSum(root.left, targetSum)
        total += self.pathSum(root.right, targetSum)
        return total
        
