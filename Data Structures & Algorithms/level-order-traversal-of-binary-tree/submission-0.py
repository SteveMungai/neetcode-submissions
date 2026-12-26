# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #Create an empty array
        res=[]
        #Handle an empty tree
        if root is None:
            return res
        #queue
        q=deque()
        # add the root
        q.append(root)

        #level order traversal
        while q:
            # Get the number of nodes at the current level
            size=len(q)
            level=[]
            for i in range(size):
                node=q.popleft()
                level.append(node.val)
            #add the left child to the queue
                if node.left is not None:
                    q.append(node.left)
            #add the right child to the queue
                if node.right is not None:
                    q.append(node.right)
        
            res.append(level)
        return res
        

        