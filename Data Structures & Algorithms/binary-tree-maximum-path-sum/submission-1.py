# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # calculate all possible combinations 
        # bfs question
        # go down to the bottom and calulate the values at each node

        self.max_sum = float('-inf')

        def gain(node):
            if not node:
                return 0
            # get rid of negative sums
            left = max(0, gain(node.left))
            right = max(0, gain(node.right))
            # calculate for max sums that are v shaped
            self.max_sum = max(self.max_sum, node.val + left + right)

            return node.val + max(left, right)


        gain(root)

        return self.max_sum
