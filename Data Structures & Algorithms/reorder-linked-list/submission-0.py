# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        head1 = head

        fast, slow = head, head
        while fast and fast.next and slow:
            fast = fast.next.next
            slow = slow.next

        prev = None 
        curr = slow.next
        slow.next = None
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        head2 = prev

        while head1 and head2:
            tmp1 = head1.next # index 1
            head1.next = head2 # index n-1
            tmp2 = head2.next # index n-2
            head2.next = tmp1
            
            head1 = tmp1
            head2 = tmp2
