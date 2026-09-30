# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def sortList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        l =[]
        cur = head
        while cur:
            l.append(cur.val)
            cur = cur.next
        l.sort()
        dum = ListNode(0)
        cur = dum
        for n in l:
            cur.next = ListNode(n)
            cur = cur.next
        return dum.next