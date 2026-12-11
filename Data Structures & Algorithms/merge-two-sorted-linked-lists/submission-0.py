# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        def addToEnd(head,newNodeVal):
            print(newNodeVal)
            curr = head
            while curr.next:
                curr = curr.next
            curr.next = ListNode(newNodeVal)
        
        newListHead = ListNode()

        if not list1:
            return list2
        if not list2:
            return list1
        
        while list1 and list2:
            print(newListHead)
            if list1.val < list2.val:
                addToEnd(newListHead,list1.val)
                list1 = list1.next
            elif list1.val > list2.val:
                addToEnd(newListHead,list2.val)
                list2 = list2.next
            elif list1.val == list2.val:
                addToEnd(newListHead,list2.val)
                addToEnd(newListHead,list1.val)
                list1=list1.next
                list2=list2.next

        if not list1:
            curr = newListHead
            while(curr.next):
                curr = curr.next
            curr.next= list2
        elif not list2:
            curr = newListHead
            while(curr.next):
                curr = curr.next
            curr.next = list1




        return newListHead.next

