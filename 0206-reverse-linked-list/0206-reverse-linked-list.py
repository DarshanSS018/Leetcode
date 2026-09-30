# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        # l = []
        # cur = head
        # while cur:
        #     l.append(cur.val)
        #     cur = cur.next
        # l.reverse()
        # cur = head
        # for n in l:
        #     cur.val = n
        #     cur = cur.next
        # return head

        previous =  None
        current = head
        while current:
            next_n = current.next
            current.next = previous
            previous = current
            current = next_n
        return previous

        

        