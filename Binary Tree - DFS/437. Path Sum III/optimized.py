# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        seen = {0: 1}
        def dfs(node, curr):
            if not node:
                return 0
            curr += node.val
            res = seen.get(curr - targetSum, 0)
            seen[curr] = seen.get(curr, 0) + 1
            res += dfs(node.left, curr) + dfs(node.right, curr)
            seen[curr] -= 1
            return res
        return dfs(root, 0)
