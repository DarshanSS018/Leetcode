# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        # l = []
        # cur = head
        # while cur:
        #     l.append(cur.val)
        #     cur = cur.next
        # rem = len(l) - n
        # cur = head
        # if rem == 0:
        #     return cur.next
        # for i in range(rem - 1):
        #     cur = cur.next
        # cur.next = cur.next.next
        # return head

        dup = ListNode(0)
        dup.next = head
        slow = dup
        fast = dup
        for i in range(n):
            fast = fast.next
        
        while fast.next:
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next
        return dup.next
        
        