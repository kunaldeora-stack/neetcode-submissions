# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    # 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> null
    # 6 -> 1 -> 2 ....-> 5 -> null
    #

    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head:
            return
        
        ## figure out the tail and the length of the linked list
        length, tail = 1, head
        while tail.next:
            tail = tail.next
            length += 1
        
        # calculate the length
        k = k % length
        if k == 0:
            return head

        # move to the pivot and then rotateRight

        curr = head
        for i in range(length - k - 1):
            curr = curr.next
        
        newHead = curr.next
        curr.next = None
        tail.next = head
        return newHead
        


        


        