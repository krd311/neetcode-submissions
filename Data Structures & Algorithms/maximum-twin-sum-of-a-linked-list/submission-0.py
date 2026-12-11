# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        slow = head
        fast = head

        ret = float("-inf")

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        
        curr = slow
        next = curr.next
        prev = None

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        

        '''
        - the two lists are of equal size
        - traverse through both at the same time
        - maintain a max value
        '''

        new = head

        while prev:
            cand = prev.val + new.val
            ret = max(ret, cand)

            prev = prev.next
            new = new.next
        return ret
        