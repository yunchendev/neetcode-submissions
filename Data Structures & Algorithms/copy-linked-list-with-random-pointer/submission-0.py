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
        # iterate through and create the copies

        curr = head

        while curr: 
            copy = Node(curr.val)
            copy.next = curr.next
            curr.next = copy
            curr = copy.next
        
        # assign random pointers to the copies
        
        curr = head
        while curr:
            if curr.random:
                # random.next because it's incremented by 1 because of the copy
                curr.next.random = curr.random.next
            curr = curr.next.next

        # separate the copied list and the original list

        curr = head
        copy_head = curr.next

        while curr:
            copy = curr.next
            curr.next = copy.next
            curr = curr.next
            if curr:
                copy.next = curr.next
        
        return copy_head