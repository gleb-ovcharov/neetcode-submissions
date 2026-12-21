from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        q = deque([[root]])
        results = []
        while q:
            nodes = q.popleft()
            result = list(node.val for node in nodes if node)
            if result:
                results.append(result)

            value = []
            for node in nodes:
                if node:
                    value.append(node.left)
                    value.append(node.right)

            if value:
                q.append(value)

        return results