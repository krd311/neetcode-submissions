# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # grab midpoint of list

        trailer = head
        leader = head
        
        while leader and leader.next:
            leader = leader.next.next
            trailer = trailer.next

        # now reverse the second half
        curr = trailer.next
        trailer.next = None
        prev = None

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next

        first = head
        second = prev

        while first and second:
            t1 = first.next
            t2 = second.next

            first.next = second
            second.next = t1

            first,second = t1,t2

                
            
