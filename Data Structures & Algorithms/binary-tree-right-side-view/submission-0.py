class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        # Array for returning values found on the right side
        res = []

        # Handle an empty tree
        if root is None:
            return res

        # Create a queue
        q = deque()
        q.append(root)

        while q:
            size = len(q)

            for i in range(size):
                node = q.popleft()

                # If this is the last node at this level
                if i == size - 1:
                    res.append(node.val)

                # Add left child
                if node.left is not None:
                    q.append(node.left)

                # Add right child
                if node.right is not None:
                    q.append(node.right)

        return res
