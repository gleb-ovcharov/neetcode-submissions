# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: TreeNode, k: int) -> int:
        results = []
        def min_k(root):

            if len(results) >= k:
                return results[k - 1]
            if root.left:
                min_k(root.left)
            results.append(root.val)
            if root.right:
                min_k(root.right)

        min_k(root)
        return results[k - 1]
