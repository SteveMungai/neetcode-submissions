
class Solution:
    def goodNodes(self, root: Optional[TreeNode]) -> int:

        # Handle empty tree
        if root is None:
            return 0

        # Counter for good nodes
        res = 0

        # Create a queue storing (node, maximum value so far)
        q = deque()
        q.append((root, root.val))

        while q:

            node, maxVal = q.popleft()

            # Check if current node is good
            if node.val >= maxVal:
                res += 1

            # Update maximum value encountered
            newMax = max(maxVal, node.val)

            # Add left child
            if node.left:
                q.append((node.left, newMax))

            # Add right child
            if node.right:
                q.append((node.right, newMax))

        return res
