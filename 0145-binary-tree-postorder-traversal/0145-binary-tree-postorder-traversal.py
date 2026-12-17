class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        def post(root: Optional[TreeNode]) -> List[int]:
            if root:
                post(root.left)
                post(root.right)
                result.append(root.val)
            return result
        return post(root)