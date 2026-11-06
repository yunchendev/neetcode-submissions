# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if k <= 1 or not head:
            return head
        dummy = ListNode(0)
        dummy.next = head
        groupPrev = dummy

        while True:
            kth = self.get_kth(groupPrev, k)
            if not kth:
                break
            
            groupNext = kth.next
            prev = groupNext
            curr = groupPrev.next

            for _ in range(k):
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            newGroupHead = prev
            newGroupTail = groupPrev.next
            groupPrev.next = newGroupHead
            groupPrev = newGroupTail
        
        return dummy.next
                
        
    
    def get_kth(self, start, k):
        node = start

        for _ in range(k):
            node = node.next
            if not node:
                return None
        
        return node