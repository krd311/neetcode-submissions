# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None

        if not head.next and n == 1:
            return None

        trail = head
        curr = head

        for i in range(n):
            curr = curr.next

        if not curr:
            return head.next

        # advance curr until it reaches end and keep a trailing pointer that starts moving after curr moves n times
        '''
        - [1,2]
        - 1, 2
        '''
        ct = 0
        while curr:
            curr = curr.next
            ct += 1

        for i in range(1,ct):
            trail = trail.next

        trail.next = trail.next.next

        return head
