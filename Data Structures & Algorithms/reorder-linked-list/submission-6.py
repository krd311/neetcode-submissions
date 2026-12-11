# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast, slow = head, head

        ct = 0

        while fast and fast.next:
            ct += 1
            slow = slow.next
            fast = fast.next.next

        temp = head
        for i in range(1,ct):
            temp = temp.next

        temp.next = None

        # slow is now the start of the second half of the list now reverse it

        curr = slow
        next = slow.next
        prev = None


        # [1, 2, 3]

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next


        # prev is the start of the reversed second half
        ret = head
        curr = ret
        firstHalf, secHalf = head, prev

        
        while firstHalf and secHalf:
            '''
            - curr starts off as the first node in the first half, so start at the second half
            - set curr to node in second half
            - advance curr
            - set curr to the next node in first half
            advance curr
            '''

            temp1, temp2 = firstHalf.next, secHalf.next

            curr.next = secHalf
            secHalf = temp2

            curr = curr.next

            if temp1:
                curr.next = temp1
                firstHalf = temp1

                curr = curr.next
            else:
                break

        curr.next = secHalf
        

