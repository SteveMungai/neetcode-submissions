
class Solution:
    def goodNodes(self, root: Optional[TreeNode]) -> int:

        def dfs(node, maxVal):

            if node is None:
                return 0

            res = 0

            # Check if current node is good
            if node.val >= maxVal:
                res += 1

            # Update maximum value
            maxVal = max(maxVal, node.val)

            # Visit left and right children
            res += dfs(node.left, maxVal)
            res += dfs(node.right, maxVal)

            return res

        return dfs(root, root.val) if root else 0
