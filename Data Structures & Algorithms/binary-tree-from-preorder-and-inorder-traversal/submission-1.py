# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_index = { val: i for i, val in enumerate(inorder)}
        # next root to consume in preorder
        self.pre_idx = 0
        def helper(left, right):
            if left > right:
                return None
            # find root
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            # create the root treenode

            root = TreeNode(root_val)

            # find the mid value
            # the key is the value
            mid = inorder_index[root_val]

            root.left = helper(left, mid - 1 )
            root.right = helper(mid + 1, right)

            return root


        return helper(0, len(inorder) - 1)