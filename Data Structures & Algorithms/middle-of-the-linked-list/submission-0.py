# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        ## apply slow and fast pointers
        ## idea is slow walks 1 and fast walks 2
        ## when fast reaches the tail, that means slow is at the middle because fast covers twice the distance

        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow

        