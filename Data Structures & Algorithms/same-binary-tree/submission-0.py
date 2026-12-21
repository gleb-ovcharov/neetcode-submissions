from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        que_p = deque([p])
        que_q = deque([q])

        while que_p and que_q:
            root_p, root_q = que_p.popleft(), que_q.popleft()
            if root_p and root_q:

                if root_p.val != root_q.val:
                    return False

                que_p.append(root_p.left)
                que_p.append(root_p.right)

                que_q.append(root_q.left)
                que_q.append(root_q.right)
            elif not ((root_p is None) & (root_q is None)):
                return False

        return True