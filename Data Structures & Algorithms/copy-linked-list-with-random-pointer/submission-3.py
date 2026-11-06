"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        # make copies

        curr = head
        while curr:
            copy = Node(curr.val)
            copy.next = curr.next
            curr.next = copy
            curr = copy.next
        

        # populate randoms
        curr = head

        # [[3,null],[3,null],[7,6],[7,null],[4,0],[4,null],[5,2],[5,null]] 

        while curr:
            if curr.random:
                curr.next.random = curr.random.next
            curr = curr.next.next

        # [[3,null],[3,null],[7,6],[7,7],[4,0],[4,1],[5,2],[5,3]]

        # separate
        curr = head
        dummy_copy = curr.next

        while curr:
            copy = curr.next
            curr.next = copy.next
            curr = copy.next
            if curr:
                copy.next = curr.next

        return dummy_copy


