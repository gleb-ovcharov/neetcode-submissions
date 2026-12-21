class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return None

        q = deque([root])

        while q:
            head = q.popleft()
            if head:
                left, right = head.left, head.right


                head.left, head.right = right, left
                q.append(left)
                q.append(right)

        return root