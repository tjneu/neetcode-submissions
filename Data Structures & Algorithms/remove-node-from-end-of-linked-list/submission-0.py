# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        prev = None
        curr = head

        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        # prev is now the head of the reversed list
        if n == 1:
            prev = prev.next
        else:
            curr = prev
            for _ in range(n - 2):
                curr = curr.next
            curr.next = curr.next.next

        # reverse back to restore the original order
        head = prev
        prev = None
        while head:
            tmp = head.next
            head.next = prev
            prev = head
            head = tmp

        return prev