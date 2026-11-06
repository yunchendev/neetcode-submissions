# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        pv, pq = p.val, q.val
        curr = root

        while curr:
            if pv < curr.val and pq < curr.val:
                curr = curr.left
            elif pv > curr.val and pq > curr.val:
                curr = curr.right
            else:
                return curr
                