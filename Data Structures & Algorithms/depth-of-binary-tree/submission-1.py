from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        
        def dfs(root, d=1, mx=0):
            mx = max(d, mx)
            if root.left:
                mx = max(dfs(root.left, d + 1, mx), mx)
            if root.right:
                mx = max(dfs(root.right, d + 1, mx), mx)
            return mx
        
    
        return dfs(root)
    



def build(nums):
    if not nums or nums[0] is None:
        return None


    root = TreeNode(nums[0])
    q = deque([root])

    i = 1
    while i < len(nums):
        root0 = q.popleft()
        if nums[i] is not None:
            root0.left = TreeNode(nums[i])
            q.append(root0.left)
        
        i += 1

        if i < len(nums) and nums[i] is not None:
            root0.right = TreeNode(nums[i])
            q.append(root0.right)
        i += 1
    
    return root


def show(root):
    q = deque([root])
    n = 1
    while q:
        for i in range(n):
            if q:
                root = q.popleft()
                if root:
                    print(" " + str(root.val), end="")
                    q.append(root.left)
                    q.append(root.right)
        print()
        n *= 2



if __name__ == "__main__":
    s = Solution()

    root = root0 = child = TreeNode()
    nums = []
    root = build(nums)
    show(root)



    print(s.maxDepth(root))