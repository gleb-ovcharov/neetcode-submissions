class Solution:
    def isValidBST(self, root: TreeNode) -> bool:

        
        def isTree(root, l=-float('inf'), r=float('inf')):
            if root.left and root.right:
                return (l < root.val < r) and isTree(root.left, l=l, r=root.val) and isTree(root.right, l=root.val, r=r)
            elif root.left:
                return (l < root.val < r) and isTree(root.left, l=l, r=root.val)
            elif root.right:
                return (l < root.val < r) and isTree(root.right, l=root.val, r=r)
            
            return l < root.val < r

        res = isTree(root)
        return res
