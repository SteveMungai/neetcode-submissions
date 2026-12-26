
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        if root is None:
            return True

        def height(node):
            if node is None:
                return 0

            left = height(node.left)
            right = height(node.right)

            return 1 + max(left, right)

        if abs(height(root.left) - height(root.right)) > 1:
            return False

        return self.isBalanced(root.left) and self.isBalanced(root.right)
