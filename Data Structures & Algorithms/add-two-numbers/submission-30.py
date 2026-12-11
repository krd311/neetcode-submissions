# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        ret = ListNode()
        retCurr = ret

        carry = 0

        while l1 or l2:
            valToAdd = 0

            l1Val = 0 
            l2Val = 0

            if l1:
                l1Val = l1.val
            if l2:
                l2Val = l2.val

            combined = l1Val + l2Val + carry
            if combined > 9:
                carry = 1
                valToAdd = combined - 10
            else:
                carry = 0
                valToAdd = combined

            retCurr.next = ListNode(valToAdd)
            retCurr = retCurr.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        # if there are remaining elements, we need to go through each element in the remaining list. if there's a carry, the values will change. if no carry, no change

        '''
        def handleRemaining(node,carry,ptr):
            tmp = node
            if carry == 1:
                while tmp:
                    toAdd = 0
                    curSum = tmp.val + carry

                    if curSum > 9:
                        carry = 1
                        toAdd = curSum - 10
                    else:
                        carry = 0
                        toAdd = curSum 
                
                    ptr.next = ListNode(toAdd)
                    ptr = ptr.next
                    tmp = tmp.next
            else:
                ptr.next = tmp

        if l1:
            handleRemaining(l1,carry,retCurr)
        elif l2:
            handleRemaining(l2,carry,retCurr)
        '''
        if l1:
            tmp = l1
            if carry == 1:
                while tmp:
                    toAdd = 0
                    curSum = tmp.val + carry

                    if curSum > 9:
                        carry = 1
                        toAdd = curSum - 10
                    else:
                        carry = 0
                        toAdd = curSum 
                
                    retCurr.next = ListNode(toAdd)
                    retCurr = retCurr.next
                    tmp = tmp.next
            else:
                retCurr.next = tmp
        elif l2:
            tmp = l2
            if carry == 1:
                while tmp:
                    toAdd = 0
                    curSum = tmp.val + carry

                    if curSum > 9:
                        carry = 1
                        toAdd = curSum - 10
                    else:
                        carry = 0
                        toAdd = curSum 
                
                    retCurr.next = ListNode(toAdd)
                    retCurr = retCurr.next
                    tmp = tmp.next
            else:
                retCurr.next = tmp
        

        
        if carry == 1:
            retCurr.next = ListNode(1)
            


        return ret.next