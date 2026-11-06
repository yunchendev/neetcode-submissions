# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_index =  {val: i for i, val in enumerate(inorder)}
        self.inorder_idx = 0

        def arrayToTree(left, right):
            if left > right:
                return None
            
            # pick current root
            root_val = preorder[self.inorder_idx]
            self.inorder_idx += 1
            root = TreeNode(root_val) 

            # create left and right subtree
            root.left = arrayToTree(left, inorder_index[root_val] - 1)
            root.right = arrayToTree(inorder_index[root_val] + 1, right)

            return root
        
        return arrayToTree(0, len(inorder) - 1)