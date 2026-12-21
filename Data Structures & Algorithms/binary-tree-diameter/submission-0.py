from functools import lru_cache
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


@lru_cache
def h(root):
    if root.left and root.right:
        return max(h(root.left), h(root.right)) + 1

    elif root.left:
        return h(root.left) + 1

    elif root.right:
        return h(root.right) + 1

    return 0


def d(root):
    if root.left and root.right:
        return max(h(root.left) + h(root.right) + 2, d(root.left), d(root.right))

    elif root.left:
        return max(h(root.left) + 1, d(root.left))

    elif root.right:
        return max(h(root.right) + 1, d(root.right))

    return 0




class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        return d(root)

