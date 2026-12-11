# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        leader = head
        trailer = head

        if not head.next:
            return None

        # advance leader n times before starting to advance trailer
        for _ in range(n):
            leader = leader.next

        # then, advance both in sync until the end
        if not leader:
            head = head.next
            return head
        
        prev = head

        while leader.next:
            prev = prev.next
            leader = leader.next
            trailer = trailer.next

        prev.next = trailer.next.next

        return head
        print(prev.val, trailer.val)
        # remove trailer node
