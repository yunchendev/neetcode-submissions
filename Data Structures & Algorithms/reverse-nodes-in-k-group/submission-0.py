# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        if k <= 1 or not head:
            return head

        dummy = ListNode(0, head)
        groupPrev = dummy

        while True:
            kth = self.get_kth(groupPrev, k) # get the kth node

            if not kth: # break if there's less than k nodes remaining
                break

            groupNext = kth.next
            prev = groupNext # 4
            curr = groupPrev.next # 1

            for _ in range(k):
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp

            # at this point the curr group is reversed but the tail has to be connected
            
             # Now prev is the k-group's new head, groupPrev.next is the new tail

            newGroupHead = prev
            newGroupTail = groupPrev.next

            groupPrev.next = newGroupHead
            groupPrev = newGroupTail  # advance anchor to tail of the reversed block

        return dummy.next
    def get_kth(self, start: ListNode,k: int) -> Optional[ListNode]:
        node = start
        for _ in range(k):
            node = node.next
            if not node:
                return None
            
        return node
